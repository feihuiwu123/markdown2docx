"""Core document beautification logic."""

from __future__ import annotations

import re

from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
from docx.enum.text import WD_ALIGN_PARAGRAPH

from .config import COLORS, CALLOUT_MAP, CALLOUT_ICONS, CODE_STYLES


# ------------------------------------------------------------------ helpers

def _set_cell_shading(cell, hex_color: str) -> None:
    cell._tc.get_or_add_tcPr().append(
        parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}" w:val="clear"/>')
    )


def _set_cell_borders(cell, color: str = "CCCCCC", size: str = "4") -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    tag = qn("w:tcBorders")
    old = tc_pr.find(tag)
    if old is not None:
        tc_pr.remove(old)
    tc_pr.append(parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'</w:tcBorders>'
    ))


def _set_cell_margins(cell, top=60, bot=60, left=100, right=100) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    tag = qn("w:tcMar")
    old = tc_pr.find(tag)
    if old is not None:
        tc_pr.remove(old)
    tc_pr.append(parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bot}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    ))


def _set_para_shading(para, hex_color: str) -> None:
    pPr = para._p.get_or_add_pPr()
    tag = qn("w:shd")
    old = pPr.find(tag)
    if old is not None:
        pPr.remove(old)
    pPr.append(parse_xml(
        f'<w:shd {nsdecls("w")} w:fill="{hex_color}" w:val="clear"/>'
    ))


def _set_para_left_border(para, hex_color: str, size: str = "24") -> None:
    pPr = para._p.get_or_add_pPr()
    tag = qn("w:pBdr")
    old = pPr.find(tag)
    if old is not None:
        pPr.remove(old)
    pPr.append(parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="{size}" w:space="8" w:color="{hex_color}"/>'
        f'</w:pBdr>'
    ))


def _set_para_indent(para, left: int = 200) -> None:
    pPr = para._p.get_or_add_pPr()
    tag = qn("w:ind")
    old = pPr.find(tag)
    if old is not None:
        pPr.remove(old)
    pPr.append(parse_xml(f'<w:ind {nsdecls("w")} w:left="{left}"/>'))


def _style_name(para) -> str:
    return para.style.name if para.style and para.style.name else ""


# --------------------------------------------------------- public functions

_CALLOUT_RE = re.compile(
    r"^\[!(" + "|".join(CALLOUT_MAP) + r")\]\s*", re.IGNORECASE,
)


def beautify_tables(doc: Document) -> int:
    """Header row → dark blue bg + white bold; even data rows → light alt bg."""
    for table in doc.tables:
        for ri, row in enumerate(table.rows):
            for cell in row.cells:
                _set_cell_borders(cell, COLORS["border"])
                _set_cell_margins(cell)
                if ri == 0:
                    _set_cell_shading(cell, COLORS["header_bg"])
                    for p in cell.paragraphs:
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        for r in p.runs:
                            r.bold = True
                            r.font.color.rgb = RGBColor.from_string(COLORS["header_text"])
                            r.font.size = Pt(10)
                elif ri % 2 == 0:
                    _set_cell_shading(cell, COLORS["alt_row"])
    return len(doc.tables)


def beautify_code_blocks(doc: Document) -> int:
    """Add light-gray bg + blue left border to code paragraphs."""
    n = 0
    for para in doc.paragraphs:
        if _style_name(para) in CODE_STYLES:
            _set_para_shading(para, COLORS["code_bg"])
            _set_para_left_border(para, COLORS["code_border"])
            _set_para_indent(para, 200)
            for r in para.runs:
                r.font.name = "Courier New"
                r.font.size = Pt(9)
            n += 1
    return n


def beautify_callouts(doc: Document) -> int:
    """Detect ``[!type]`` markers and apply callout styling."""
    n = 0
    for para in doc.paragraphs:
        text = (para.text or "").strip()
        m = _CALLOUT_RE.match(text)
        if not m:
            continue
        ctype = m.group(1).lower()
        bg = COLORS[CALLOUT_MAP[ctype][0]]
        bd = COLORS[CALLOUT_MAP[ctype][1]]
        icon = CALLOUT_ICONS.get(ctype, "\u2139\ufe0f")
        for r in para.runs:
            if _CALLOUT_RE.match(r.text):
                cleaned = _CALLOUT_RE.sub("", r.text).strip()
                r.text = f"{icon} {cleaned}" if cleaned else f"{icon} {ctype.upper()}"
                r.bold = True
                break
        _set_para_shading(para, bg)
        _set_para_left_border(para, bd)
        _set_para_indent(para, 200)
        n += 1
    return n


def beautify_headings(doc: Document) -> int:
    """Ensure heading colors match the design system."""
    n = 0
    for para in doc.paragraphs:
        sn = _style_name(para)
        if sn in ("Heading 1", "Heading 2"):
            for r in para.runs:
                r.font.color.rgb = RGBColor.from_string(COLORS["heading_12"])
                r.bold = True
            n += 1
        elif sn == "Heading 3":
            for r in para.runs:
                r.font.color.rgb = RGBColor.from_string(COLORS["heading_3"])
                r.bold = True
            n += 1
    return n


def beautify(input_path: str, output_path: str) -> dict[str, int]:
    """Run the full beautification pipeline. Returns per-step counts."""
    doc = Document(input_path)
    stats = {
        "headings":    beautify_headings(doc),
        "tables":      beautify_tables(doc),
        "code_blocks": beautify_code_blocks(doc),
        "callouts":    beautify_callouts(doc),
    }
    doc.save(output_path)
    return stats
