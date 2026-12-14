#!/usr/bin/env python3
"""Regression guards for historical chapter immutability and bilingual title order."""
from pathlib import Path
import re
import unittest
from skeleton_audit import get_fixed_headings,audit_skeleton


class ImmutableHeadingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        lines=[]
        for level,name in get_fixed_headings():
            title = name + (' \u2013 Example area' if name.startswith('Map ') else '')
            lines.append('#'*level+' '+title+'\nFact-based destination-specific visitor information.')
        cls.good='\n\n'.join(lines)

    def test_complete_canonical_skeleton_accepted(self):
        self.assertEqual(audit_skeleton(self.good),[])

    def test_missing_canonical_topic_is_rejected(self):
        for heading in ['Literature','Art & Craft','Events & Festivals','Diet & Cuisine','Railways & Metro','Roads & Highways','Buses & Taxis']:
            with self.subTest(heading=heading):
                changed=re.sub(r'^### '+re.escape(heading)+r'$', '### Removed Venue', self.good, flags=re.M)
                self.assertTrue(any(heading in e for e in audit_skeleton(changed)))

    def test_retired_labels_and_double_headings(self):
        for section, labels in [('Culture', ('Literature & Art','Art','Delicacy','Events')),
                                ('Transportation', ('Bus','Bus & Auto','Metro','Railways','Highway','Roads'))]:
            for label in labels:
                with self.subTest(label=label):
                    title = '## ' + section
                    bad = self.good.replace(title, title + '\n### ' + label + ' \u2014 Legacy', 1)
                    self.assertTrue(any('Retired topic' in x for x in audit_skeleton(bad)))
        bad = self.good.replace('### Literature', '### Literature\n### LITERATURE - Alternative')
        self.assertTrue(any('Duplicate topic' in x for x in audit_skeleton(bad)))
        self.assertEqual(audit_skeleton(self.good + '\n### Bus\n'), [])

    def test_formatted_and_bilingual_variants(self):
        for label in ('Literature\uff08\u6587\u5b66\uff09','**Literature** \u2014 Local works','Art\uff5cArts'):
            bad = self.good.replace('## Culture', '## Culture\n### '+label)
            self.assertTrue(audit_skeleton(bad))
        for title in ('History', 'Schedule'):
            bad = self.good.replace('## '+title, '## '+title+'\n## '+title)
            self.assertTrue(any('Duplicate heading' in e for e in audit_skeleton(bad)))

    def test_approved_around_area_spelling(self):
        bad=self.good.replace('## Around Area','## Around Aera')
        self.assertTrue(any('Around Area' in e for e in audit_skeleton(bad)))

    def test_bilingual_title_english_before_chinese(self):
        self.assertEqual(audit_skeleton(self.good+'\n### Museum — '+chr(0x4e2d)+chr(0x6587)+'\n'),[])
        bad=self.good+'\n### '+chr(0x4e2d)+chr(0x6587)+' — Museum\n'
        self.assertTrue(any('English' in e for e in audit_skeleton(bad)))

    def test_moved_topic_fails_parent_check(self):
        bad=self.good.replace('### Art & Craft','### Placeholder')+'\n### Art & Craft\n'
        self.assertTrue(any('Art & Craft' in e for e in audit_skeleton(bad)))

    def test_process_appendix_cannot_be_exported(self):
        bad=self.good+'\n# Appendix / Working Notes\n## Visual Asset Checklist\n'
        self.assertTrue(any('appendix' in e.lower() for e in audit_skeleton(bad)))

    def test_required_maps_are_not_optional(self):
        bad=self.good.replace('### Map J \u2013 Example area','### Map J')
        self.assertTrue(any('Map J' in e for e in audit_skeleton(bad)))


    def test_schedule_retains_original_parent_level_and_position(self):
        fixed = get_fixed_headings()
        self.assertEqual(fixed.count((2, 'Schedule')), 1)
        self.assertNotIn((1, 'Schedule'), fixed)
        self.assertLess(fixed.index((1, 'Accommodation')), fixed.index((1, 'Attractions & Schedule')))
        self.assertLess(fixed.index((3, 'Map J')), fixed.index((2, 'Schedule')))
        bad = self.good.replace('## Schedule', '# Schedule')
        self.assertTrue(any('Schedule' in error for error in audit_skeleton(bad)))
        block = '## Schedule\nFact-based destination-specific visitor information.\n\n'
        moved = self.good.replace(block, '').replace('# Accommodation', block + '# Accommodation')
        self.assertTrue(any('Wrong parent' in error and 'Schedule' in error for error in audit_skeleton(moved)))

    def test_exporter_sets_h1_h2_page_breaks(self):
        from tempfile import TemporaryDirectory
        from docx import Document
        from export_brochure import write_docx
        with TemporaryDirectory() as tmp:
            path = Path(tmp)
            manuscript = path / 'body.md'
            manuscript.write_text('# Arrival & Departure\n\n<!-- Hidden note -->\n\n## Arrival\nArrival facts.\n# Accommodation\nHotel facts.\n# Attractions & Schedule\nOverview.\n## Schedule\nPlan facts.\n### Day One\nDaily facts.\n' + 'Visitor information for the formatting fixture. ' * 30, encoding='utf8')
            dest = path / 'test.docx'
            write_docx(manuscript, dest, request={'destination':'Nagoya','country':'Japan','start_date':'2027-01-23','end_date':'2027-01-30'})
            headings = [p for p in Document(dest).paragraphs if p.style.name.startswith('Heading ')]
            self.assertEqual([p.text for p in headings if p.style.name == 'Heading 1'], ['Arrival & Departure', 'Accommodation', 'Attractions & Schedule'])
            for p in headings:
                self.assertEqual(bool(p.paragraph_format.page_break_before), p.style.name in ('Heading 1','Heading 2') and p.text != 'Arrival')

    def test_pagination_gate_rejects_h2_without_break(self):
        from tempfile import TemporaryDirectory
        from docx import Document
        from media_utils import verify_heading_pagination
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'test.docx'
            doc = Document()
            h1 = doc.add_heading('Arrival & Departure', level=1)
            h1.paragraph_format.page_break_before = True
            doc.add_paragraph('Arrival facts.')
            doc.add_heading('Arrival', level=2)
            doc.save(path)
            with self.assertRaisesRegex(RuntimeError, 'Heading 2'):
                verify_heading_pagination(path, Path(tmp) / 'unused.pdf')

    def test_pdf_gate_checks_separate_h2_destination_page(self):
        from tempfile import TemporaryDirectory
        from docx import Document
        from media_utils import verify_heading_pagination
        import fitz
        with TemporaryDirectory() as tmp:
            path = Path(tmp)
            doc = Document()
            for text, level in [('Arrival & Departure', 1), ('Arrival', 2)]:
                if level == 2:
                    doc.add_paragraph('Arrival facts.')
                doc.add_heading(text, level=level).paragraph_format.page_break_before = True
            doc.save(path / 'test.docx')
            pdf = fitz.open()
            page = pdf.new_page()
            page.insert_text((72, 80), 'Arrival & Departure')
            page.insert_text((72, 110), 'Arrival')
            pdf.set_toc([[1, 'Arrival & Departure', 1], [2, 'Arrival', 1]])
            pdf.save(path / 'bad.pdf')
            pdf.close()
            with self.assertRaisesRegex(RuntimeError, 'shares a page'):
                verify_heading_pagination(path / 'test.docx', path / 'bad.pdf')
            pdf = fitz.open()
            pdf.new_page().insert_text((72, 80), 'Arrival & Departure')
            pdf.new_page().insert_text((72, 80), 'Arrival')
            pdf.set_toc([[1, 'Arrival & Departure', 1], [2, 'Arrival', 2]])
            pdf.save(path / 'good.pdf')
            pdf.close()
            verify_heading_pagination(path / 'test.docx', path / 'good.pdf')

            doc = Document()
            doc.add_heading('Arrival & Departure', level=1).paragraph_format.page_break_before = True
            doc.add_heading('Arrival', level=2).paragraph_format.page_break_before = False
            doc.save(path / 'adjacent.docx')
            verify_heading_pagination(path / 'adjacent.docx', path / 'bad.pdf')
            with self.assertRaisesRegex(RuntimeError, 'must share a page'):
                verify_heading_pagination(path / 'adjacent.docx', path / 'good.pdf')

if __name__=='__main__':unittest.main()
