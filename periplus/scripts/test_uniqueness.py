"""Regression cases for one-use prose and imagery across the publishing pipeline."""
import io
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw
from docx import Document
import fitz
from reader_qa import audit_reader_text
from uniqueness import VisualAudit, docx_errors, pdf_errors


def picture(color='navy'):
    image = Image.new('RGB', (840, 560), 'beige')
    brush = ImageDraw.Draw(image)
    for n in range(12):
        brush.ellipse((60*n, 8*n, 84+60*n, 450-3*n), fill=color)
    return image


def fileobj(img, fmt='PNG'):
    stream = io.BytesIO()
    img.save(stream, fmt, quality=70)
    stream.seek(0)
    return stream


class UniquenessTests(unittest.TestCase):
    def test_formatted_prose_and_links(self):
        a = 'Leave the station through the east gate and look for the museum across the canal.'
        b = a.replace('east', '**East**').replace('museum', '[museum](https://museum.invalid/)')
        self.assertIn('Duplicate paragraph', audit_reader_text(a + '\n\n### Route\n' + b, {})[0])

    def test_near_copy(self):
        a = ('The waterside trail passes three old warehouses before reaching the observation '
             'deck on the opposite bank. Bring a wide lens to capture the full facade.')
        b = a.replace('wide lens', 'wide zoom')
        self.assertIn('Near-duplicate', audit_reader_text(a+'\n\n'+b, {})[0])

    def test_cjk_paragraph(self):
        a = '\u5f53\u5929\u4e0b\u5348\u53ef\u4ee5\u6cbf\u7740\u6cb3\u5cb8\u6b65\u884c\u53bb\u53c2\u89c2\u9644\u8fd1\u7684\u7f8e\u672f\u9986\u7136\u540e\u4e58\u5730\u94c1\u56de\u9152\u5e97\u53d6\u884c\u674e'
        self.assertTrue(audit_reader_text(a+'\n\n'+a, {}))

    def test_short_facts_and_table_labels(self):
        self.assertFalse(audit_reader_text('Gate 1, 09:15\n\nGate 1, 09:15\n\n| Time | Gate |\n|---|---|\n| 09:15 | 1 |', {}))

    def test_renamed_and_recompressed_images(self):
        check = VisualAudit()
        check.add('original', fileobj(picture()))
        check.add('renamed', fileobj(picture()))
        check.add('resized', fileobj(picture().resize((510,340)), 'JPEG'))
        self.assertEqual(len(check.errors), 2)
        self.assertIn('Visually similar', check.errors[1])

    def test_attribution_and_url_separators(self):
        credit = 'Photo: Kyoto City Tourism Association, CC BY 4.0'
        self.assertFalse(audit_reader_text(credit + '\n\n' + credit, {}))
        a = 'https://example.org\u3002' + '\u6cbf\u6cb3\u5411\u5317\u6b65\u884c' * 5
        self.assertTrue(audit_reader_text(a + '\n\n' + a, {}))

    def test_aspect_change_and_small_crop(self):
        check = VisualAudit()
        check.add('one', fileobj(picture()))
        check.add('two', fileobj(picture().resize((630,400))))
        check.add('three', fileobj(picture().crop((13,9,827,551))))
        self.assertEqual(len(check.errors), 2)

    def test_different_colors_and_graphics(self):
        check = VisualAudit()
        check.add('one', fileobj(picture()))
        check.add('two', fileobj(picture('maroon')))
        self.assertEqual(check.errors, [])

    def test_repeated_word_relationship(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp)/'card.png'
            picture().save(path)
            doc = Document()
            doc.add_picture(str(path))
            assets = [{'file':path.name}]
            self.assertEqual(docx_errors(doc, assets, tmp), [])
            doc.add_picture(str(path))
            self.assertTrue(any('Duplicate image' in x for x in docx_errors(doc, assets, tmp)))

    def test_pdf_running_header(self):
        with fitz.open() as doc:
            for _ in range(3):
                doc.new_page().insert_text((120,32), 'Seven Ninths Travel Brochure')
            self.assertFalse(pdf_errors(doc))

    def test_repeated_pdf_resource(self):
        with fitz.open() as doc:
            rect = fitz.Rect(20,20,340,240)
            image = doc.new_page().insert_image(rect, stream=fileobj(picture()).getvalue())
            self.assertFalse(pdf_errors(doc))
            doc.new_page().insert_image(rect, xref=image)
            errors = pdf_errors(doc)
            self.assertTrue(any('page 1' in e and 'page 2' in e for e in errors))

    def test_pdf_reencoded_copy(self):
        with fitz.open() as doc:
            rect = fitz.Rect(20,20,340,240)
            for fmt in ('PNG','JPEG'):
                doc.new_page().insert_image(rect, stream=fileobj(picture(),fmt).getvalue())
            self.assertTrue(pdf_errors(doc))


if __name__ == '__main__':
    unittest.main()
