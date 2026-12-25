"""Render the v8 manuscript and figures; all paths are local to the package.

Run from the end folder: python code/build_v8.py
Dependencies: numpy, matplotlib, reportlab, pillow, pypdf. Poppler renders previews.
"""
from pathlib import Path
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'Localite_et_intrication_v8.md'
DEST = ROOT / 'Localite_et_intrication_v8.pdf'
FIGURES = ROOT / 'figures'
TMP = ROOT / '_build/pdf'
for directory in (DEST.parent, FIGURES, TMP):
    directory.mkdir(parents=True, exist_ok=True)
os.environ.setdefault('MPLCONFIGDIR', str(TMP / 'mpl_cache'))
bundled = Path.home() / '.cache/codex-runtimes/codex-primary-runtime/dependencies'
if (bundled / 'python/Lib/site-packages').is_dir():
    sys.path.append(str(bundled / 'python/Lib/site-packages'))

import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt, mathtext, font_manager
from PIL import Image as PILImage, ImageDraw
from pypdf import PdfReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle,
    PageBreak, KeepTogether,
)

BLUE = '#23566e'
INK = '#202b32'
ORANGE = '#ad6134'
MARGIN = 52
WIDTH = A4[0] - 2 * MARGIN


FONTDIR = Path(matplotlib.get_data_path()) / 'fonts/ttf'
for name, filename in [('Body', 'DejaVuSerif.ttf'), ('BodyBold', 'DejaVuSerif-Bold.ttf'),
                       ('BodyItalic', 'DejaVuSerif-Italic.ttf'), ('Sans', 'DejaVuSans.ttf'),
                       ('SansBold', 'DejaVuSans-Bold.ttf'), ('Mono', 'DejaVuSansMono.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(FONTDIR / filename)))
pdfmetrics.registerFontFamily('Body', normal='Body', bold='BodyBold',
                             italic='BodyItalic', boldItalic='BodyBold')
pdfmetrics.registerFontFamily('Sans', normal='Sans', bold='SansBold',
                             italic='Sans', boldItalic='SansBold')
styles = {
    'body': ParagraphStyle('body', fontName='Body', fontSize=10.05, leading=14.05,
                           spaceAfter=7.1, alignment=TA_JUSTIFY,
                           allowWidows=0, allowOrphans=0, textColor=colors.HexColor(INK)),
    'title': ParagraphStyle('title', fontName='SansBold', fontSize=23, leading=28,
                            spaceAfter=8, textColor=colors.HexColor(BLUE), keepWithNext=True),
    'subtitle': ParagraphStyle('subtitle', fontName='Sans', fontSize=13.1, leading=18,
                               spaceAfter=10, textColor=colors.HexColor(BLUE), keepWithNext=True),
    'meta': ParagraphStyle('meta', fontName='Sans', fontSize=8.5, leading=12,
                           spaceAfter=17, textColor=colors.HexColor('#65727c'), keepWithNext=True),
    'h2': ParagraphStyle('h2', fontName='SansBold', fontSize=13, leading=17,
                         spaceBefore=11, spaceAfter=9, keepWithNext=True,
                         textColor=colors.HexColor(BLUE)),
    'h3': ParagraphStyle('h3', fontName='SansBold', fontSize=10.4, leading=14,
                         spaceBefore=7, spaceAfter=7, keepWithNext=True),
    'caption': ParagraphStyle('caption', fontName='BodyItalic', fontSize=8.6,
                              leading=11.6, spaceAfter=11, allowWidows=0, allowOrphans=0),
    'table': ParagraphStyle('table', fontName='Sans', fontSize=9.2, leading=12.4,
                            alignment=TA_CENTER),
    'refs': ParagraphStyle('refs', fontName='Body', fontSize=8.8, leading=12.2,
                           spaceAfter=7, allowWidows=0, allowOrphans=0),
    'number': ParagraphStyle('number', fontName='Body', fontSize=9.1,
                             alignment=TA_RIGHT),
}
styles['lead'] = ParagraphStyle('lead', parent=styles['body'], keepWithNext=True)


def inline(text):
    parts = re.split(r'(`[^`]+`|\[[^\]]+\]\(https?://[^\s)]+\))', text)
    out = []
    symbols = ['I_A,+', 'I_A,−', 'I_B,+', 'I_B,−', 'P_Ψ−', 'λ_ch', 'C_½', 'L_½',
               'T_C', 'P_det', 'E_C', 'S_C', 'A_st', 'C_st', 'E_A', 'E_B', 'L_A', 'L_B',
               'F_j,s', 'u_j,s', 'E_j', 'p_r', 'ψ_r', 'δ_ik', 'z_k', 'P_-', 'T_brut',
               'T_N', 'M_st', 'I_2', 'I_3', 'I_4', 'ρ_A', 'ρ_j', 'G_st',
               'λ_ch', 'E_N', 'z_H', 'z_V', 'z_i', 'z_j', 'δ_ij', 'F_s', 'G_t', 'u_+', 'u_−',
               'I_A', 'I_B', 'ρ_c', 'ψ_δ,Φ', 'α_0', 'α_1', 'β_0', 'β_1']
    for part in parts:
        if part.startswith('`') and part.endswith('`'):
            out.append('<font name="Mono" size="8.1">' + html.escape(part[1:-1]) + '</font>')
            continue
        match = re.fullmatch(r'\[([^\]]+)\]\((https?://[^\s)]+)\)', part)
        if match:
            out.append(f'<link href="{html.escape(match[2], quote=True)}" color="{BLUE}">'
                       f'<u>{html.escape(match[1])}</u></link>')
            continue
        escaped = html.escape(part)
        escaped = re.sub(r' (?=[:;!?%])', '&nbsp;', escaped)
        escaped = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', escaped)
        escaped = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<i>\1</i>', escaped)
        for symbol in symbols:
            base, sub = symbol.split('_', 1)
            escaped = re.sub(r'(?<!\w)' + re.escape(symbol) + r'(?!\w)',
                             base + '<sub>' + sub + '</sub>', escaped)
        escaped = escaped.replace('⟩_z', '⟩<sub>z</sub>')
        escaped = escaped.replace('z^(j)', 'z<sup>(j)</sup>').replace('M^(r)', 'M<sup>(r)</sup>')
        escaped = escaped.replace('2^N', '2<sup>N</sup>')
        out.append(escaped)
    return ''.join(out)


eq_report = []


def equation(source):
    number_match = re.search(r'\\tag\{(\d+)\}', source)
    if not number_match:
        raise ValueError(f'Unnumbered equation: {source}')
    number = int(number_match[1])
    latex = re.sub(r'\\tag\{\d+\}', '', source).strip()
    boxed = latex.startswith(r'\boxed{') and latex.endswith('}')
    if boxed:
        latex = latex[len(r'\boxed{'):-1]
    latex = ' '.join(latex.split())
    # Expand valid TeX shorthand for matplotlib's narrower mathtext grammar.
    latex = re.sub(r'\\mathcal\s+([A-Za-z])', r'\\mathcal{\1}', latex)
    latex = latex.replace(r'\sqrt2', r'\sqrt{2}').replace(r'\tfrac', r'\frac')
    latex = latex.replace(r'\frac12', r'\frac{1}{2}').replace(r'\frac14', r'\frac{1}{4}')
    latex = latex.replace(r'\frac1\pi', r'\frac{1}{\pi}').replace(r'\frac p2', r'\frac{p}{2}')
    latex = re.sub(r'(\\frac\{[^{}]*\})2', r'\1{2}', latex)
    path = TMP / f'equation_{number:02d}.png'
    mathtext.math_to_image('$' + latex + '$', str(path),
                          prop=font_manager.FontProperties(size=11.8), dpi=360, format='png')
    with PILImage.open(path) as im:
        w, h = im.size
    available = WIDTH - 48 - (16 if boxed else 0)
    natural_width = w * 72 / 360
    scale = min(1., available / natural_width)
    eq_report.append({'number': number, 'latex': latex, 'scale': scale, 'boxed': boxed})
    image = Image(str(path), width=natural_width * scale, height=h * 72 / 360 * scale)
    image.hAlign = 'CENTER'
    table = Table([[image, Paragraph(f'({number})', styles['number'])]],
                  colWidths=[WIDTH - 36, 36])
    commands = [('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('ALIGN', (0, 0), (0, 0), 'CENTER'),
                ('TOPPADDING', (0, 0), (-1, -1), 7 if boxed else 3),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 7 if boxed else 3),
                ('LEFTPADDING', (0, 0), (-1, -1), 3),
                ('RIGHTPADDING', (0, 0), (-1, -1), 3)]
    if boxed:
        commands.extend([('BOX', (0, 0), (-1, -1), .8, colors.HexColor(BLUE)),
                         ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f0f6f7'))])
    table.setStyle(TableStyle(commands))
    return KeepTogether([Spacer(1, 2), table, Spacer(1, 9)])


section_pages = []


class PaperDoc(SimpleDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and hasattr(flowable, 'section_label'):
            label = flowable.section_label
            key = 'section_' + hashlib.sha256(label.encode()).hexdigest()[:10]
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(label, key, level=0, closed=False)
            section_pages.append({'title': label, 'page': self.page})


def parse(text):
    lines = text.splitlines()
    story = []
    i = 0
    refs = False
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line == '<!-- annexes -->':
            story.append(PageBreak())
            i += 1
            continue
        if line == '<!-- page -->':
            story.append(PageBreak())
            i += 1
            continue
        if line == '$$':
            end = i + 1
            while end < len(lines) and lines[end].strip() != '$$':
                end += 1
            if end == len(lines):
                raise ValueError('Unclosed display equation')
            story.append(equation('\n'.join(lines[i+1:end])))
            i = end + 1
            continue
        if line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                cells = [x.strip() for x in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[-: ]+', x) for x in cells):
                    rows.append([Paragraph(inline(x), styles['table']) for x in cells])
                i += 1
            table = Table(rows, colWidths=[WIDTH/len(rows[0])] * len(rows[0]), repeatRows=1)
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#eaf1f4')),
                ('LINEBELOW', (0, 0), (-1, 0), .7, colors.HexColor('#91a9b5')),
                ('LINEBELOW', (0, -1), (-1, -1), .5, colors.HexColor('#91a9b5')),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('TOPPADDING', (0, 0), (-1, -1), 7),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
            ]))
            story.append(KeepTogether([table, Spacer(1, 10)]))
            continue
        if line.startswith('!['):
            match = re.fullmatch(r'!\[([^\]]*)\]\((.+)\)', line)
            path = (SOURCE.parent / match[2]).resolve()
            with PILImage.open(path) as im:
                width, height = im.size
            group = [Image(str(path), width=WIDTH, height=WIDTH * height / width), Spacer(1, 5)]
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1
            if i < len(lines) and lines[i].startswith('*Figure'):
                group.append(Paragraph(inline(lines[i].strip()[1:-1]), styles['caption']))
                i += 1
            story.append(KeepTogether(group))
            continue
        if line.startswith('#'):
            level = len(line) - len(line.lstrip('#'))
            label = line[level:].strip()
            kind = {1: 'title', 2: 'h2', 3: 'h3'}[level]
            if label == 'Cohérence de paire et invariance des champs établis':
                kind = 'subtitle'
            if label == 'Références':
                refs = True
            para = Paragraph(inline(label), styles[kind])
            if kind == 'h2':
                para.section_label = label
            story.append(para)
            i += 1
            continue
        paragraph = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(('#', '$$', '|', '![', '<!--')):
            paragraph.append(lines[i].strip())
            i += 1
        value = ' '.join(paragraph)
        kind = 'meta' if value.startswith('Christian Revoire') else ('refs' if refs else 'body')
        if kind == 'body' and value.endswith(':'):
            kind = 'lead'
        story.append(Paragraph(inline(value), styles[kind]))
    # Keep an introductory sentence with its equation/table, including when the
    # following object is already a KeepTogether wrapper.
    grouped = []
    for flow in reversed(story):
        if isinstance(flow, Paragraph) and getattr(flow.style, 'keepWithNext', False) and grouped:
            following = grouped.pop()
            content = following._content if isinstance(following, KeepTogether) else [following]
            grouped.append(KeepTogether([flow, *content]))
        else:
            grouped.append(flow)
    return list(reversed(grouped))


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor('#cad7dc'))
    canvas.setLineWidth(.4)
    canvas.line(MARGIN, 37, A4[0] - MARGIN, 37)
    canvas.setFillColor(colors.HexColor('#65727c'))
    canvas.setFont('Sans', 7.5)
    canvas.drawString(MARGIN, 25, 'Localité et intrication | v8.0 | Premier jet du 25 décembre 2026')
    canvas.drawRightString(A4[0] - MARGIN, 25, str(doc.page))
    canvas.restoreState()


def main():
    from make_figures import main as make_v8_figures
    make_v8_figures()
    source = SOURCE.read_text(encoding='utf-8')
    source_hash = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    document = PaperDoc(str(DEST), pagesize=A4, leftMargin=MARGIN, rightMargin=MARGIN,
                        topMargin=43, bottomMargin=51,
                        title='Localité et intrication', author='Christian Revoire',
                        subject='Version 8 : cohérence de paire et invariance des champs établis')
    document.build(parse(source), onFirstPage=footer, onLaterPages=footer)
    reader = PdfReader(DEST)
    extracted = [page.extract_text() for page in reader.pages]
    main_pages = next(item['page'] for item in section_pages if item['title'].startswith('Annexe A')) - 1
    expected_numbers = list(range(1, 65))
    assert [item['number'] for item in eq_report] == expected_numbers
    for number in expected_numbers:
        assert any(f'({number})' in page for page in extracted), f'Equation {number} absent from PDF'
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == source_hash
    report = {'source': str(SOURCE), 'pdf': str(DEST), 'source_sha256': source_hash,
              'pages': len(reader.pages), 'main_pages': main_pages, 'equations': len(eq_report),
              'min_equation_scale': min(item['scale'] for item in eq_report),
              'words_total': len(source.split()),
              'words_main': len(source.split('<!-- annexes -->')[0].split()),
              'section_pages': section_pages,
              'characters_by_page': [len(page) for page in extracted],
              'equation_details': eq_report}
    (TMP / 'build_report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    public_report = {key: value for key, value in report.items() if key != 'equation_details'}
    public_report['source'] = SOURCE.name
    public_report['pdf'] = DEST.name
    (ROOT / 'reports/pdf_build.json').write_text(json.dumps(public_report, ensure_ascii=False, indent=2), encoding='utf-8')
    poppler = shutil.which('pdftoppm')
    if poppler:
        subprocess.run([poppler, '-r', '110', '-png', str(DEST), str(TMP/'page')], check=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        images = sorted(TMP.glob('page-*.png'), key=lambda p: int(p.stem.split('-')[-1]))
        images = images[:len(reader.pages)]
        for start in range(0, len(images), 6):
            sheet = PILImage.new('RGB', (960, 2034), '#e7eaec')
            draw = ImageDraw.Draw(sheet)
            for index, path in enumerate(images[start:start+6]):
                with PILImage.open(path) as im:
                    im.thumbnail((454, 643))
                    col, row = index % 2, index // 2
                    x, y = 13 + col * 480, 26 + row * 678
                    sheet.paste(im, (x, y))
                    draw.text((x, y - 18), 'Page ' + str(start + index + 1), fill='#202b32')
            sheet.save(TMP / f'contact_{start//6+1}.png')
    print(json.dumps({key: value for key, value in report.items() if key not in ('equation_details', 'section_pages')},
                     ensure_ascii=False))


if __name__ == '__main__':
    main()
