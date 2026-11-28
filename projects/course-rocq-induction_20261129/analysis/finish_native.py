#!/usr/bin/env python3
"""Finish the chapter deck's native text formatting and section metadata.

Usage: .venv/bin/python <project>/analysis/finish_native.py
Dependencies: lxml, Pillow.
"""

import copy
import json
import posixpath
import sys
import uuid
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree as ET
from PIL import ImageFont

SCRIPTS_DIR = Path('/home/zyr/myCode/ppt-master/skills/ppt-master/scripts')
sys.path.insert(0, str(SCRIPTS_DIR))
from console_encoding import configure_utf8_stdio

configure_utf8_stdio()
PROJECT = Path(__file__).resolve().parents[1]
NS = {
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
    'p14': 'http://schemas.microsoft.com/office/powerpoint/2010/main',
}


def tag(prefix: str, name: str) -> str:
    return '{' + NS[prefix] + '}' + name


def main() -> int:
    plan = json.loads((PROJECT / 'analysis/fill_plan.json').read_text(encoding='utf-8'))
    export = max((PROJECT / 'exports').glob('*.pptx'), key=lambda p: p.stat().st_mtime)
    with ZipFile(export) as archive:
        parts = {name: archive.read(name) for name in archive.namelist()}
    presentation = ET.fromstring(parts['ppt/presentation.xml'])
    slide_ids = presentation.find('p:sldIdLst', NS)
    relationships = ET.fromstring(parts['ppt/_rels/presentation.xml.rels'])
    targets = {r.get('Id'): posixpath.normpath('ppt/' + r.get('Target')) for r in relationships}
    relationship_id = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
    checks = []
    fonts = {
        False: '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
        True: '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',
    }
    for index, planned in enumerate(plan['slides'], 1):
        name = targets[slide_ids[index - 1].get(relationship_id)]
        root = ET.fromstring(parts[name])
        shapes = {
            sp.find('p:nvSpPr/p:cNvPr', NS).get('id'): sp
            for sp in root.findall('.//p:sp', NS)
        }
        for replacement in planned['replacements']:
            shape_id = replacement['slot_id'].split('_sh')[1]
            sp = shapes[shape_id]
            body = sp.find('p:txBody', NS)
            template = body.find('a:p', NS)
            ppr = template.find('a:pPr', NS)
            rpr = body.find('.//a:rPr', NS)
            ppr = copy.deepcopy(ppr) if ppr is not None else ET.Element(tag('a', 'pPr'))
            rpr = copy.deepcopy(rpr) if rpr is not None else ET.Element(tag('a', 'rPr'))
            for child in list(body):
                if child.tag == tag('a', 'p'):
                    body.remove(child)
            is_code = planned['source_slide'] == 53 and shape_id == '7'
            # Remove inherited blank lines and paragraph gaps without shrinking fonts.
            for child in list(ppr):
                if ET.QName(child).localname in {'spcBef', 'spcAft', 'lnSpc'}:
                    ppr.remove(child)
            font_px = int(rpr.get('sz', '2400')) / 100 * 4 / 3
            spacing_px = 29.3 if is_code else font_px * 1.25
            spacing = ET.SubElement(ppr, tag('a', 'lnSpc'))
            ET.SubElement(spacing, tag('a', 'spcPts'), val=str(round(spacing_px * 75)))
            lines = replacement['text'].split('\n')
            for line in lines:
                paragraph = ET.SubElement(body, tag('a', 'p'))
                paragraph.append(copy.deepcopy(ppr))
                run = ET.SubElement(paragraph, tag('a', 'r'))
                run.append(copy.deepcopy(rpr))
                text = ET.SubElement(run, tag('a', 't'))
                text.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
                text.text = line
            xfrm = sp.find('p:spPr/a:xfrm', NS)
            origin = xfrm.find('a:off', NS)
            size = xfrm.find('a:ext', NS)
            left = int(origin.get('x')) / 9525
            top = int(origin.get('y')) / 9525
            font = ImageFont.truetype(fonts[is_code], round(font_px * 4))
            width = max(font.getlength(line) / 4 for line in lines)
            # Source text frames use no-wrap autofit. Give them explicit safe extents.
            size.set('cx', str(round(min(980 - left, max(int(size.get('cx')) / 9525, width + 8)) * 9525)))
            size.set('cy', str(round((len(lines) * spacing_px + 2) * 9525)))
            right = left + width
            bottom = top + len(lines) * spacing_px
            checks.append({'slide': index, 'slot': replacement['slot_id'],
                           'right_px': round(right, 1), 'bottom_px': round(bottom, 1)})
            if right > 990 or bottom > 765:
                raise RuntimeError(f'Text exceeds canvas: {checks[-1]}')
            if is_code and bottom > 610:
                raise RuntimeError(f'Code exceeds its panel: {checks[-1]}')
        if planned['source_slide'] == 53:
            panel = shapes['5'].find('p:spPr/a:solidFill', NS)
            for child in list(panel):
                panel.remove(child)
            ET.SubElement(panel, tag('a', 'srgbClr'), val='E6E6EF')
        parts[name] = ET.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
    ext_list = presentation.find('p:extLst', NS)
    if ext_list is None:
        ext_list = ET.SubElement(presentation, tag('p', 'extLst'))
    section_uri = '{521415D9-36F7-43E2-AB2F-B90AF26B5E84}'
    for ext in list(ext_list):
        if ext.get('uri') == section_uri:
            ext_list.remove(ext)
    ext = ET.SubElement(ext_list, tag('p', 'ext'), uri=section_uri)
    sections = ET.SubElement(ext, tag('p14', 'sectionLst'), nsmap={'p14': NS['p14']})
    current = None
    for index, planned in enumerate(plan['slides']):
        section = 'Outline' if index == 0 else planned['section']
        if section != current:
            item = ET.SubElement(sections, tag('p14', 'section'), name=section,
                                 id='{' + str(uuid.uuid5(uuid.NAMESPACE_URL, section)).upper() + '}')
            ids = ET.SubElement(item, tag('p14', 'sldIdLst'))
            current = section
        ET.SubElement(ids, tag('p14', 'sldId'), id=slide_ids[index].get('id'))
    parts['ppt/presentation.xml'] = ET.tostring(
        presentation, xml_declaration=True, encoding='UTF-8', standalone=True)
    with ZipFile(export, 'w', ZIP_DEFLATED) as archive:
        for name, data in parts.items():
            archive.writestr(name, data)
    (PROJECT / 'validation/native-layout-check.json').write_text(
        json.dumps({'slide_count': len(plan['slides']), 'text_frames': checks,
                    'measurement': 'DejaVu fallback font metrics; not an Office render.'}, indent=2) + '\n',
        encoding='utf-8')
    print(f'Formatted {len(plan["slides"])} slides and checked {len(checks)} text frames: {export}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
