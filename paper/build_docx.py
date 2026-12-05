"""Build the submission .docx from paper/draft.md using the official Apart template's styles.

  python3 paper/build_docx.py [--template <template.docx>] [--out paper/submission.docx]

Keeps the template's title block (title, author table, abstract, footnote) and section styles; replaces the
guidance body with draft.md converted from a small Markdown subset (headings, paragraphs, nested bullets,
numbered lists, pipe tables, images, **bold**, *italic*, `code`). The draft's top note block (lines starting
with '>') and the title line are skipped. Inline `[...]`/`NOTES...` code spans are highlighted yellow so open
placeholders are impossible to miss in the rendered PDF.
"""
import argparse
import os
import re
import struct
import zipfile
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "paper", "template", "Copy of Threat Intelligence and Threat Modelling Hackathon submission template.docx")
W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
FONT = '<w:rFonts w:ascii="Old Standard TT" w:cs="Old Standard TT" w:eastAsia="Old Standard TT" w:hAnsi="Old Standard TT"/>'
TEXT_W = 9360  # 6.5 in in dxa (Letter, 1 in margins)


def rpr(b=False, i=False, mono=False, hl=False, sz=None, color=None):
    f = ('<w:rFonts w:ascii="Courier New" w:hAnsi="Courier New" w:cs="Courier New"/>' if mono else FONT)
    return ("<w:rPr>" + f + ("<w:b/><w:bCs/>" if b else "") + ("<w:i/><w:iCs/>" if i else "")
            + (f'<w:color w:val="{color}"/>' if color else "")
            + (f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>' if sz else "")
            + ('<w:highlight w:val="yellow"/>' if hl else "") + "</w:rPr>")


def runs(text, sz=None, base_b=False, base_i=False):
    out = []
    for tok in re.split(r"(\*\*[^*]+\*\*|`[^`]+`|(?<![\w*])\*[^*\s][^*]*\*(?!\w))", text):
        if not tok:
            continue
        b, i, mono, hl = base_b, base_i, False, False
        if tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            tok, b = tok[2:-2], True
        elif tok.startswith("`") and tok.endswith("`"):
            tok = tok[1:-1]
            if tok.startswith("[") or tok.startswith("NOTES"):
                hl = True
            else:
                mono = True
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            tok, i = tok[1:-1], True
        out.append(f'<w:r>{rpr(b, i, mono, hl, sz)}<w:t xml:space="preserve">{escape(tok)}</w:t></w:r>')
    return "".join(out)


def para(text, style=None, num=None, lvl=0, sz=None, align=None, after=120, keep=False):
    ppr = ""
    if style:
        ppr += f'<w:pStyle w:val="{style}"/>'
    if keep:
        ppr += "<w:keepNext/>"
    if num is not None:
        ppr += f'<w:numPr><w:ilvl w:val="{lvl}"/><w:numId w:val="{num}"/></w:numPr><w:ind w:left="{720 + 360 * lvl}" w:hanging="360"/>'
    ppr += f'<w:spacing w:before="0" w:after="{after}"/>'
    if align:
        ppr += f'<w:jc w:val="{align}"/>'
    return f"<w:p><w:pPr>{ppr}</w:pPr>{runs(text, sz)}</w:p>"


def heading(text, level, newpage=False):
    if level == 2:
        style, sz, color, before = "Heading2", 28, "434343", 240
    else:
        style, sz, color, before = "Heading3", 24, "666666", 160
    ppr = (f'<w:pStyle w:val="{style}"/><w:keepNext/>' + ("<w:pageBreakBefore/>" if newpage else "")
           + f'<w:spacing w:before="{0 if newpage else before}" w:after="80"/>')
    r = f'<w:r>{rpr(b=True, sz=sz, color=color)}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'
    return f"<w:p><w:pPr>{ppr}</w:pPr>{r}</w:p>"


def table(rows):
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    lens = [max(len(re.sub(r"[*`]", "", r[c])) for r in rows) for c in range(ncol)]
    wts = [min(max(l, 4), 60) for l in lens]
    widths = [int(TEXT_W * w / sum(wts)) for w in wts]
    widths[-1] += TEXT_W - sum(widths)
    border = "".join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="999999"/>'
                     for s in ("top", "left", "bottom", "right", "insideH", "insideV"))
    x = (f'<w:tbl><w:tblPr><w:tblW w:w="{TEXT_W}" w:type="dxa"/><w:tblBorders>{border}</w:tblBorders>'
         f'<w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="60" w:type="dxa"/><w:right w:w="60" w:type="dxa"/></w:tblCellMar>'
         f'</w:tblPr><w:tblGrid>' + "".join(f'<w:gridCol w:w="{w}"/>' for w in widths) + "</w:tblGrid>")
    for k, r in enumerate(rows):
        x += "<w:tr>" + ('<w:trPr><w:tblHeader/><w:cantSplit/></w:trPr>' if k == 0 else '<w:trPr><w:cantSplit/></w:trPr>')
        for c, cell in enumerate(r):
            shade = '<w:shd w:val="clear" w:color="auto" w:fill="EEEEEE"/>' if k == 0 else ""
            x += (f'<w:tc><w:tcPr><w:tcW w:w="{widths[c]}" w:type="dxa"/>{shade}</w:tcPr>'
                  f'<w:p><w:pPr><w:spacing w:before="20" w:after="20" w:line="240" w:lineRule="auto"/></w:pPr>'
                  f'{runs(cell.strip(), sz=17, base_b=(k == 0))}</w:p></w:tc>')
        x += "</w:tr>"
    return x + "</w:tbl>" + para("", after=60)


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    return struct.unpack(">II", head[16:24])


def image(rid, n, path):
    w, h = png_size(path)
    cx = int(6.5 * 914400)
    cy = int(cx * h / w)
    return (f'<w:p><w:pPr><w:keepNext/><w:spacing w:before="60" w:after="60"/><w:jc w:val="center"/></w:pPr><w:r><w:drawing>'
            f'<wp:inline distT="0" distB="0" distL="0" distR="0" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">'
            f'<wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{100 + n}" name="Figure {n}"/>'
            f'<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
            f'<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:nvPicPr><pic:cNvPr id="{100 + n}" name="fig{n}.png"/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/>'
            f'<a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
            f'</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>')


def convert(md, paper_dir):
    lines = md.split("\n")
    out, images, nums = [], [], []
    i = 0
    num_list = None
    newpage = False
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s == "<!-- newpage -->":
            newpage = True
            i += 1
            continue
        if not s or s == "---":
            num_list = None
            i += 1
            continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"\s*:?-+:?\s*", c) for c in cells):
                    rows.append(cells)
                i += 1
            out.append(table(rows))
            continue
        m = re.match(r"!\[[^\]]*\]\(([^)]+)\)", s)
        if m:
            path = os.path.normpath(os.path.join(paper_dir, m.group(1)))
            images.append(path)
            out.append(image(f"rIdImg{len(images)}", len(images), path))
            i += 1
            continue
        m = re.match(r"(#{2,4}) (.*)", s)
        if m:
            out.append(heading(m.group(2), min(len(m.group(1)), 3), newpage))
            newpage = False
            i += 1
            continue
        m = re.match(r"( *)- (.*)", ln)
        if m:
            out.append(para(m.group(2), num=3, lvl=len(m.group(1)) // 2, after=40))
            i += 1
            continue
        m = re.match(r"( *)(\d+)\. (.*)", ln)
        if m:
            if m.group(1) == "":
                if num_list is None:
                    nums.append(len(nums))
                    num_list = 100 + nums[-1]
                out.append(para(m.group(3), num=num_list, lvl=0, after=40))
            else:
                out.append(para(m.group(3), num=3, lvl=len(m.group(1)) // 2, after=40))
            i += 1
            continue
        num_list = None
        keep = s.startswith("**Table") or s.startswith("**Figure")
        out.append(para(s, keep=keep and s.startswith("**Table")))
        i += 1
    return "".join(out), images, len(nums)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--template", default=TEMPLATE)
    ap.add_argument("--md", default=os.path.join(ROOT, "paper", "draft.md"))
    ap.add_argument("--out", default=os.path.join(ROOT, "paper", "submission.docx"))
    a = ap.parse_args()
    md = open(a.md).read()
    title = re.search(r"^# (.*)$", md, re.M).group(1)
    abstract = md[md.index("## Abstract") + len("## Abstract"):md.index("## 1. Introduction")].strip()
    abstract_text = abstract.split("\n")[0] if not abstract.startswith("`NOTES") else \
        "[ABSTRACT: 150–250 words, to be written by the author]"
    body_md = md[md.index("## 1. Introduction"):]
    body, images, nlists = convert(body_md, os.path.dirname(os.path.abspath(a.md)))

    zin = zipfile.ZipFile(a.template)
    files = {n: zin.read(n) for n in zin.namelist()}
    doc = files["word/document.xml"].decode()
    b0 = doc.index("<w:body>") + len("<w:body>")
    # keep the title-block table (first <w:tbl> ... matching </w:tbl>) and the paragraphs around it
    t0 = doc.index("<w:tbl>", b0) if "<w:tbl>" in doc[b0:] else doc.index("<w:tbl ", b0)
    depth, k = 0, t0
    for m in re.finditer(r"<w:tbl[ >]|</w:tbl>", doc[t0:]):
        depth += 1 if m.group(0) != "</w:tbl>" else -1
        if depth == 0:
            k = t0 + m.end()
            break
    head = doc[b0:k]
    sect = doc[doc.index("<w:sectPr", k):doc.index("</w:body>")]
    head = head.replace(">PROJECT TITLE<", f">{escape(title)}<")
    # replace the 6-slot author grid (innermost table holding "Author name 1") with one centred author block
    ia = head.index(">Author name 1<")
    ts = head.rfind("<w:tbl>", 0, ia)
    depth = 0
    for m in re.finditer(r"<w:tbl>|</w:tbl>", head[ts:]):
        depth += 1 if m.group(0) == "<w:tbl>" else -1
        if depth == 0:
            te = ts + m.end()
            break
    m_auth = re.search(r"^Authors: (.*)$", md, re.M)
    authors = [tuple(x.strip() for x in a.split("|")) for a in m_auth.group(1).split(";")] if m_auth else []
    AW = 6000
    cw = AW // max(1, len(authors))
    nob = "".join(f'<w:{b} w:val="nil"/>' for b in ("top", "left", "bottom", "right", "insideH", "insideV"))
    atab = (f'<w:tbl><w:tblPr><w:tblW w:w="{AW}" w:type="dxa"/><w:jc w:val="center"/><w:tblBorders>{nob}</w:tblBorders>'
            f'<w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>' + "".join(f'<w:gridCol w:w="{cw}"/>' for _ in authors) + "</w:tblGrid><w:tr>")
    for name, aff in authors:
        atab += (f'<w:tc><w:tcPr><w:tcW w:w="{cw}" w:type="dxa"/></w:tcPr>' + para(name, align="center", after=0)
                 + para(aff, align="center", after=60) + "</w:tc>")
    atab += "</w:tr></w:tbl>"
    head = head[:ts] + atab + head[te:]
    # abstract: replace the three guidance runs with one run
    abs_start = head.index("Summarize your project")
    p_start = head.rfind("<w:r>", 0, abs_start) if head.rfind("<w:r>", 0, abs_start) > head.rfind("<w:r ", 0, abs_start) else head.rfind("<w:r ", 0, abs_start)
    p_end = head.index("</w:p>", abs_start)
    head = head[:p_start] + runs(abstract_text, base_i=not abstract_text.startswith("[")) + head[p_end:]
    files["word/document.xml"] = (doc[:b0] + head + body + sect + doc[doc.index("</w:body>"):]).encode()

    # numbering: fresh restarted decimal lists
    num = files["word/numbering.xml"].decode()
    extra = "".join(f'<w:num w:numId="{100 + j}"><w:abstractNumId w:val="5"/><w:lvlOverride w:ilvl="0">'
                    f'<w:startOverride w:val="1"/></w:lvlOverride></w:num>' for j in range(nlists))
    files["word/numbering.xml"] = num.replace("</w:numbering>", extra + "</w:numbering>").encode()
    # images
    rels = files["word/_rels/document.xml.rels"].decode()
    add = ""
    for j, p in enumerate(images, 1):
        files[f"word/media/fig{j}.png"] = open(p, "rb").read()
        add += (f'<Relationship Id="rIdImg{j}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
                f'Target="media/fig{j}.png"/>')
    files["word/_rels/document.xml.rels"] = rels.replace("</Relationships>", add + "</Relationships>").encode()
    ct = files["[Content_Types].xml"].decode()
    if 'Extension="png"' not in ct:
        ct = ct.replace("<Default ", '<Default Extension="png" ContentType="image/png"/><Default ', 1)
    files["[Content_Types].xml"] = ct.encode()

    with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED) as z:
        for n, d in files.items():
            if not n.endswith("/"):
                z.writestr(n, d)
    print(f"wrote {a.out}: {len(images)} images, {nlists} numbered lists")


if __name__ == "__main__":
    main()
