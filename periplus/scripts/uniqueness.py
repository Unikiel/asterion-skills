"""Check each representation independently. Report both locations for repair."""
from __future__ import annotations

import hashlib
import io
import re
import unicodedata
from collections import Counter, defaultdict
from difflib import SequenceMatcher


def prose_errors(paragraphs):
    """Compare substantive prose while tolerating short labels, credits and facts."""
    seen, grams, errors = {}, defaultdict(list), []
    for location, text in paragraphs:
        text = unicodedata.normalize('NFKC', text).casefold()
        text = re.sub(r'https?://[^\s\u3002\uff01\uff1f\u3001\u3400-\u9fff]+', '', text)
        # A required attribution may recur for different views by one author.
        if len(text) <= 180 and re.match(r'^\s*(?:photo(?:graph)?(?: credit)?|credit|\u7167\u7247|\u6444\u5f71)\s*:', text):
            if re.search(r'\b(?:cc(?:0|[ -]by)|public domain|copyright)\b|\u00a9', text):
                continue
        key = ''.join(c for c in text if c.isalnum())
        if len(key) < 24 or sum(c.isalpha() for c in key) < 20:
            continue
        if key in seen:
            errors.append(f'Duplicate paragraph: {seen[key]} and {location}')
            continue
        seen[key] = location
        if len(key) < 64:
            continue
        # Require substantial matching runs before doing a sequence comparison.
        pieces = {key[i:i+9] for i in range(len(key)-8)}
        candidates = Counter(other for piece in pieces for other in grams[piece])
        for other, common in candidates.most_common():
            if common < len(pieces) * .40:
                break
            if min(len(other), len(key)) < .85 * max(len(other), len(key)):
                continue
            if SequenceMatcher(None, other, key, autojunk=False).ratio() >= .92:
                errors.append(f'Near-duplicate paragraph: {seen[other]} and {location}')
                break
        for piece in pieces:
            grams[piece].append(key)
    return errors


def manuscript_errors(text):
    from markdown_it import MarkdownIt
    paragraphs = []
    tokens = MarkdownIt('commonmark').enable('table').parse(text)
    for index, token in enumerate(tokens):
        if token.type != 'inline' or tokens[index-1].type != 'paragraph_open':
            continue
        visible = ''.join(t.content for t in token.children or [] if t.type in ('text', 'code_inline'))
        paragraphs.append((f'manuscript line {token.map[0]+1}', visible))
    return prose_errors(paragraphs)


class VisualAudit:
    """One instance per format. Retain thumbnails, never a gallery of full images."""
    def __init__(self):
        self.exact = {}
        self.previews = []
        self.errors = []

    def add(self, location, source):
        from PIL import Image, ImageOps, ImageChops, ImageStat
        with Image.open(source) as raw:
            im = ImageOps.exif_transpose(raw).convert('RGB')
            size = im.size
            key = (size, hashlib.sha256(im.tobytes()).digest())
            if key in self.exact:
                self.errors.append(f'Duplicate image: {self.exact[key]} and {location}')
                return
            self.exact[key] = location
            preview = im.resize((64, 64), Image.Resampling.LANCZOS)
        ratio = size[0] / size[1]
        # Flat graphics need a stricter comparison than textured photographs.
        detail = ImageStat.Stat(preview.convert('L')).stddev[0]
        for prior, aspect, other, contrast in self.previews:
            if abs(aspect / ratio - 1) > .12:
                continue
            diff = ImageStat.Stat(ImageChops.difference(preview, other))
            limit = min(8, max(1.5, min(detail, contrast) * .16))
            matches = max(diff.rms) <= limit and max(diff.mean) <= limit * .8
            if not matches and min(detail, contrast) > 14 and max(diff.mean) < 24:
                # Compare small symmetric crops only if a coarse view already agrees.
                for first, second in ((preview, other), (other, preview)):
                    for inset in (1, 2, 3):
                        crop = first.crop((inset, inset, 64-inset, 64-inset)).resize((64,64))
                        delta = ImageStat.Stat(ImageChops.difference(crop, second))
                        if max(delta.mean) < limit and max(delta.rms) < limit * 1.8:
                            matches = True
                            break
                    if matches:
                        break
            if matches:
                self.errors.append(f'Visually similar images: {prior} and {location}. Check resizing or recompression.')
                break
        self.previews.append((location, ratio, preview, detail))


def docx_errors(document, assets, project):
    """Count XML draws, even when several pictures use the same relationship."""
    from docx.oxml.ns import qn
    from pathlib import Path
    declared = {hashlib.sha256((Path(project)/a['file']).read_bytes()).digest(): a['file'] for a in assets}
    draws = Counter()
    audit = VisualAudit()
    text = []
    for n, para in enumerate(document.element.body.xpath('.//w:p'), 1):
        where = f'DOCX paragraph {n}'
        style = para.xpath('./w:pPr/w:pStyle/@w:val')
        if not style or not style[0].lower().startswith(('toc', 'heading')):
            text.append((where, ''.join(para.xpath('.//w:t/text()'))))
        for i, blip in enumerate(para.xpath('.//a:blip'), 1):
            rid = blip.get(qn('r:embed'))
            if not rid or rid not in document.part.related_parts:
                audit.errors.append(f'Unembedded image in {where}')
                continue
            blob = document.part.related_parts[rid].blob
            digest = hashlib.sha256(blob).digest()
            if digest in declared:
                draws[declared[digest]] += 1
            audit.add(f'{where} picture {i}', io.BytesIO(blob))
    for name in declared.values():
        if not draws[name]:
            audit.errors.append(f'DOCX requires one placement of {name}, found {draws[name]}')
    return audit.errors + prose_errors(text)


def pdf_errors(pdf):
    """Inspect painted images including inline data, plus independent body blocks."""
    import fitz
    audit = VisualAudit()
    text = []
    exact = {}
    for page in pdf:
        where = f'PDF page {page.number + 1}'
        skip = set()
        for index, info in enumerate(page.get_image_info(hashes=True), 1):
            loc = f'{where} image {index}'
            digest = info['digest']
            if digest in exact:
                skip.add(info['number'])
                audit.errors.append(f'Duplicate PDF placement: {exact[digest]} and {loc}')
            else:
                exact[digest] = loc
        # Unlike get_images(), the text page contains individual displayed images.
        blocks = page.get_text('dict', flags=fitz.TEXT_PRESERVE_IMAGES)['blocks']
        for i, block in enumerate(blocks, 1):
            loc = f'{where} block {i}'
            if block['type'] == 1 and block['number'] not in skip:
                audit.add(loc, io.BytesIO(block['image']))
            elif block['type'] == 0:
                value = ''.join(s['text'] for line in block['lines'] for s in line['spans'])
                if block['bbox'][1] < page.rect.height * .07 and ''.join(value.split()).casefold() == 'sevenninthstravelbrochure':
                    continue
                text.append((loc, value))
    return audit.errors + prose_errors(text)
