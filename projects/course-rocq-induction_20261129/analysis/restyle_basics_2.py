#!/usr/bin/env python3
"""Apply the Basics-2 native visual conventions directly to induction.pptx.

Usage: .venv/bin/python <project>/analysis/restyle_basics_2.py
Dependencies: lxml, Pillow; uses the repository notes-part writer.
"""

import copy
import json
import posixpath
import re
import shutil
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree as ET
from PIL import ImageFont

SCRIPTS_DIR = Path('/home/zyr/myCode/ppt-master/skills/ppt-master/scripts')
sys.path.insert(0, str(SCRIPTS_DIR))
from console_encoding import configure_utf8_stdio
from template_fill_pptx.notes import _find_notes_master_target, _slide_rels_with_notes

configure_utf8_stdio()
PROJECT = Path(__file__).resolve().parents[1]
COURSE = PROJECT.parent / 'course-rocq'
TARGET = COURSE / 'induction.pptx'
NS = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
RANGES = [
    [(1, 3)], [(4, 30)], [(49, 92)], [(31, 48), (93, 139)],
    [(140, 158)], [(159, 177)], [(178, 197)], [(198, 203)],
    [(204, 222), (233, 237)], [(223, 232)], [(238, 263)],
    [(264, 280)], [(281, 307)], [(308, 327)], [(328, 333)],
    [(334, 353)], [(354, 367)], [(368, 418)], [(419, 429)],
    [(430, 447)], [(448, 484)], [(485, 513)], [(514, 535)],
    [(536, 545)], [(546, 565)], [(566, 590)], [(591, 613)],
    [(614, 640)], [(641, 650), (658, 663)], [(651, 657)],
    [(664, 677)], [(678, 691)], [(692, 705)], [(706, 739)],
    [(740, 748)], [(749, 764)],
]
TACTICS = re.compile(r'\b(induction|intros|rewrite|replace|destruct|reflexivity|simpl)\b')


def q(prefix: str, name: str) -> str:
    return '{' + NS[prefix] + '}' + name


def serialize(root: ET.Element) -> bytes:
    return ET.tostring(root, encoding='UTF-8', xml_declaration=True, standalone=True)


def text_of(shape: ET.Element) -> str:
    return '\n'.join(''.join(p.xpath('.//a:t/text()', namespaces=NS))
                     for p in shape.findall('p:txBody/a:p', NS))


def place(shape: ET.Element, x: float, y: float, w: float, h: float) -> None:
    transform = shape.find('p:spPr/a:xfrm', NS)
    transform.find('a:off', NS).attrib.update({'x': str(round(x * 9525)), 'y': str(round(y * 9525))})
    transform.find('a:ext', NS).attrib.update({'cx': str(round(w * 9525)), 'cy': str(round(h * 9525))})


def fill(shape: ET.Element, color: str | None) -> None:
    props = shape.find('p:spPr', NS)
    for child in list(props):
        if ET.QName(child).localname in {'solidFill', 'noFill', 'gradFill', 'pattFill'}:
            props.remove(child)
    new_fill = ET.Element(q('a', 'solidFill') if color else q('a', 'noFill'))
    if color:
        ET.SubElement(new_fill, q('a', 'srgbClr'), val=color)
    anchor = next((n for n in props if ET.QName(n).localname in
                   {'ln', 'effectLst', 'effectDag', 'scene3d', 'sp3d', 'extLst'}), None)
    props.insert(props.index(anchor) if anchor is not None else len(props), new_fill)


def write_text(shape: ET.Element, text: str, *, size: float, color: str,
               bullet_level: int | None = None, code: bool = False,
               emphasize: bool = False, line_px: float | None = None) -> None:
    body = shape.find('p:txBody', NS)
    body_pr = body.find('a:bodyPr', NS)
    body_pr.attrib.update({'wrap': 'none', 'lIns': '0', 'rIns': '0', 'tIns': '0', 'bIns': '0', 'anchor': 't'})
    for child in list(body_pr):
        if ET.QName(child).localname in {'spAutoFit', 'normAutofit', 'noAutofit'}:
            body_pr.remove(child)
    ET.SubElement(body_pr, q('a', 'noAutofit'))
    for child in list(body):
        if child.tag == q('a', 'p'):
            body.remove(child)
    for line in text.split('\n'):
        if bullet_level is not None:
            line = re.sub(r'^\s*•\s*', '', line)
        paragraph = ET.SubElement(body, q('a', 'p'))
        props = ET.SubElement(paragraph, q('a', 'pPr'), algn='l')
        if bullet_level is not None and line.strip():
            props.attrib.update({'marL': str(190500 + bullet_level * 171450),
                                 'indent': '-152400', 'lvl': str(bullet_level)})
        spacing = ET.SubElement(props, q('a', 'lnSpc'))
        ET.SubElement(spacing, q('a', 'spcPts'), val=str(round((line_px or size * 4 / 3 * 1.25) * 75)))
        if bullet_level is not None and line.strip():
            ET.SubElement(props, q('a', 'buFont'), typeface='Arial')
            ET.SubElement(props, q('a', 'buChar'), char='•' if bullet_level == 0 else '◦')
        else:
            ET.SubElement(props, q('a', 'buNone'))
        pieces = []
        cursor = 0
        for match in TACTICS.finditer(line) if emphasize else []:
            pieces.extend([(line[cursor:match.start()], color),
                           (match.group(), '79B9FF' if code else '0070C0')])
            cursor = match.end()
        pieces.append((line[cursor:], color))
        for content, ink in pieces:
            if not content:
                continue
            run = ET.SubElement(paragraph, q('a', 'r'))
            rp = ET.SubElement(run, q('a', 'rPr'), lang='en-US', sz=str(round(size * 100)))
            ET.SubElement(ET.SubElement(rp, q('a', 'solidFill')), q('a', 'srgbClr'), val=ink)
            for script in ['latin', 'ea', 'cs']:
                ET.SubElement(rp, q('a', script), typeface='Consolas' if code else '+mn-lt')
            node = ET.SubElement(run, q('a', 't'))
            node.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
            node.text = content


def clone_text(prototype: ET.Element, identity: int, name: str) -> ET.Element:
    shape = copy.deepcopy(prototype)
    shape.find('p:nvSpPr/p:cNvPr', NS).attrib.update({'id': str(identity), 'name': name})
    fill(shape, None)
    return shape


def main() -> int:
    backup = COURSE / 'induction.before-basics-2-style.pptx'
    suffix = 0
    while backup.exists():
        suffix += 1
        backup = COURSE / f'induction.before-basics-2-style-{suffix}.pptx'
    shutil.copy2(TARGET, backup)
    with ZipFile(TARGET) as archive:
        entries = {name: archive.read(name) for name in archive.namelist()}
    with ZipFile(COURSE / 'Basics-2.pptx') as archive:
        sample = ET.fromstring(archive.read('ppt/slides/slide3.xml'))
    band_prototype = next(s for s in sample.findall('.//p:sp', NS)
                          if s.find('p:nvSpPr/p:cNvPr', NS).get('name') == 'Reference style — purple title band')
    presentation = ET.fromstring(entries['ppt/presentation.xml'])
    rels = ET.fromstring(entries['ppt/_rels/presentation.xml.rels'])
    targets = {r.get('Id'): posixpath.normpath('ppt/' + r.get('Target')) for r in rels}
    paths = [targets[s.get(q('r', 'id'))] for s in presentation.find('p:sldIdLst', NS)]
    plan = json.loads((PROJECT / 'analysis/fill_plan.json').read_text(encoding='utf-8'))
    source_lines = (COURSE / 'lf/Induction.v').read_text(encoding='utf-8').splitlines()
    notes_master = _find_notes_master_target(entries)
    content_types = ET.fromstring(entries['[Content_Types].xml'])
    report = []
    source_map = ['# Induction source and style map', '',
                  'Direct native edits follow the visual conventions in `Basics-2.pptx`.', '',
                  '| Slide | Section | Teaching focus | Induction.v lines |',
                  '| --- | --- | --- | --- |']
    for index, (path, planned) in enumerate(zip(paths, plan['slides']), 1):
        root = ET.fromstring(entries[path])
        tree = root.find('p:cSld/p:spTree', NS)
        shapes = {sp.find('p:nvSpPr/p:cNvPr', NS).get('id'): sp
                  for sp in root.findall('.//p:sp', NS)}
        before = {key: text_of(shape) for key, shape in shapes.items()}
        next_id = max(int(n.get('id')) for n in root.findall('.//p:cNvPr', NS)) + 1
        title_id = '2' if planned['source_slide'] == 53 else '3'
        title = shapes[title_id]
        title_text = before[title_id]
        place(title, 32, 8, 960, 50)
        write_text(title, title_text, size=27, color='FFFFFF', line_px=39.6)
        existing_band = next((s for s in shapes.values()
                              if not text_of(s) and s.find('p:spPr/a:solidFill/a:schemeClr', NS) is not None
                              and s.find('p:spPr/a:solidFill/a:schemeClr', NS).get('val') == 'accent1'), None)
        if existing_band is None:
            band = copy.deepcopy(band_prototype)
            band.find('p:nvSpPr/p:cNvPr', NS).set('id', str(next_id))
            next_id += 1
            tree.insert(2, band)
        else:
            place(existing_band, 0, 0, 1024, 64)
        focus = planned['purpose']
        if planned['source_slide'] == 53:
            topic = shapes['6']
            write_text(topic, focus, size=16, color='262686', bullet_level=0, line_px=26)
            place(topic, 50, 87, 924, 40)
            intro = shapes['3']
            write_text(intro, before['3'], size=18, color='171717', bullet_level=0,
                       emphasize=True, line_px=30)
            place(intro, 55, 148, 916, 64)
            code = shapes['7']
            code_lines = before['7'].split('\n')
            write_text(code, before['7'], size=16.5, color='F5F5FA', code=True,
                       emphasize=True, line_px=28)
            place(code, 72, 256, 880, len(code_lines) * 28 + 4)
            fill(shapes['5'], '272735')
            place(shapes['5'], 48, 240, 928, max(130, len(code_lines) * 28 + 32))
            write_text(shapes['9'], before['9'], size=16.5, color='171717',
                       bullet_level=0, emphasize=True, line_px=28)
            place(shapes['9'], 55, 625, 916, 62)
        elif planned['source_slide'] == 3:
            topic = clone_text(title, next_id, 'Teaching focus')
            next_id += 1
            write_text(topic, focus, size=16, color='262686', bullet_level=0, line_px=26)
            place(topic, 50, 87, 924, 40)
            tree.append(topic)
            for heading, body, y in [('5', '6', 152), ('8', '9', 310), ('11', '12', 468)]:
                write_text(shapes[heading], before[heading], size=21, color='3333B2',
                           bullet_level=0, line_px=35)
                place(shapes[heading], 55, y, 916, 42)
                write_text(shapes[body], before[body], size=18, color='171717',
                           bullet_level=1, emphasize=True, line_px=30)
                place(shapes[body], 55, y + 46, 916, 68)
            fill(shapes['14'], None)
            for key, y in [('15', 625), ('16', 665)]:
                write_text(shapes[key], before[key], size=18, color='171717',
                           bullet_level=0, emphasize=True, line_px=30)
                place(shapes[key], 55, y, 916, 34)
        else:
            section_names = []
            for s in plan['slides'][1:]:
                if s['section'] not in section_names:
                    section_names.append(s['section'])
            for key, name, y in zip(['5', '6', '7', '8', '9', '12', '13'], section_names,
                                    [146, 206, 266, 326, 386, 446, 506]):
                write_text(shapes[key], name, size=21, color='3333B2', bullet_level=0, line_px=35)
                place(shapes[key], 55, y, 916, 42)
            for key in ['11']:
                if key in shapes:
                    fill(shapes[key], None)
            for key, y in [('15', 625), ('16', 665)]:
                write_text(shapes[key], before[key], size=18, color='171717', bullet_level=0, line_px=30)
                place(shapes[key], 55, y, 916, 34)
        label = ', '.join(f'{a}–{b}' for a, b in RANGES[index - 1])
        footer = clone_text(title, next_id, 'Source reference and slide number')
        next_id += 1
        write_text(footer, f'Induction.v · {label}                                      {index:02} / 36',
                   size=10.5, color='B42318', line_px=18)
        place(footer, 55, 726, 916, 24)
        tree.append(footer)
        entries[path] = serialize(root)
        note = '\n'.join([focus, f'Source: Induction.v, lines {label}', ''] + [
            '\n'.join(source_lines[a - 1:b]) for a, b in RANGES[index - 1]])
        number = int(re.search(r'slide(\d+)\.xml$', path).group(1))
        relpath = posixpath.join(posixpath.dirname(path), '_rels', posixpath.basename(path) + '.rels')
        slide_rels, note_entries = _slide_rels_with_notes(
            entries.get(relpath), slide_number=number, notes_text=note,
            notes_master_target=notes_master)
        entries[relpath] = slide_rels
        entries.update(note_entries)
        for part in note_entries:
            if part.endswith('.xml'):
                ET.SubElement(content_types, '{http://schemas.openxmlformats.org/package/2006/content-types}Override',
                              PartName='/' + part,
                              ContentType='application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml')
        if planned['source_slide'] == 53:
            assert text_of(shapes['7']) == before['7'], f'Code changed on slide {index}'
        report.append({'slide': index, 'section': planned['section'], 'focus': focus,
                       'source_lines': RANGES[index - 1]})
        source_map.append(f'| {index:02} | {planned["section"]} | {focus} | {label} |')
    entries['[Content_Types].xml'] = serialize(content_types)
    for key in entries:
        if key.endswith('.xml') or key.endswith('.rels'):
            ET.fromstring(entries[key])
    with ZipFile(TARGET, 'w', ZIP_DEFLATED) as archive:
        for key, value in entries.items():
            archive.writestr(key, value)
    (PROJECT / 'validation/basics-2-style-report.json').write_text(
        json.dumps({'backup': str(backup), 'output': str(TARGET), 'slides': report}, indent=2) + '\n',
        encoding='utf-8')
    source_map.extend(['', 'Applied features: purple title bands, enlarged topic labels, native bullet levels, '
                       'dark code panels with light text, blue tactic emphasis, source/page footers, '
                       'and source passages in speaker notes. Existing native sections remain intact.', '',
                       'Validation uses native XML and fallback font measurements; an Office render is unavailable.'])
    (COURSE / 'induction-source-map.md').write_text('\n'.join(source_map) + '\n', encoding='utf-8')
    print(f'Updated {TARGET}; backup: {backup}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
