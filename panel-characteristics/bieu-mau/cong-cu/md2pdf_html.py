"""Chuyển phiếu Markdown (tập con: tiêu đề, đoạn, bảng, danh sách, code, ---) sang HTML in A4."""
import html, re, sys, pathlib

src, dst, footer = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
lines = src.read_text(encoding='utf-8').splitlines()


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)          # link -> chữ
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    return s


def cells(row):
    return [c.strip() for c in row.strip().strip('|').split('|')]


ENTRY_W = {'Mã': 7, 'R (Ω)': 7, 'Giờ': 8, 'Ghi chú': 24}
out, i, in_sec = [], 0, False


def close_sec():
    global in_sec
    if in_sec:
        out.append('</section>')
        in_sec = False


while i < len(lines):
    ln = lines[i]
    if ln.startswith('```'):
        j = i + 1
        while not lines[j].startswith('```'):
            j += 1
        out.append('<pre>' + html.escape('\n'.join(lines[i + 1:j])) + '</pre>')
        i = j + 1
        continue
    m = re.match(r'^(#{1,3}) (.*)', ln)
    if m:
        lvl = len(m.group(1))
        if lvl <= 3:
            close_sec()
        if lvl == 3:
            keep = ' keep' if re.match(r'[LD]\d', m.group(2)) else ''
            out.append(f'<section class="block{keep}">')
            in_sec = True
        if lvl == 2:
            out.append('<section class="h2wrap">')
            in_sec = True
        out.append(f'<h{lvl}>{inline(m.group(2))}</h{lvl}>')
        i += 1
        continue
    if ln.strip() == '---':
        close_sec()
        out.append('<hr>')
        i += 1
        continue
    if ln.startswith('|'):
        rows = []
        while i < len(lines) and lines[i].startswith('|'):
            rows.append(cells(lines[i]))
            i += 1
        head, body = rows[0], rows[2:]
        entry = any(c == '' for r in body for c in r)
        overview = 'Mã lượt đã đo' in head
        cls = ' class="overview"' if overview else (' class="entry"' if entry else '')
        t = [f'<table{cls}>']
        if entry and head[0] == 'Mã' and len(head) == 10:
            rest = (100 - sum(ENTRY_W.values())) / (len(head) - len(ENTRY_W))
            t.append('<colgroup>' + ''.join(
                f'<col style="width:{ENTRY_W.get(h, rest):.1f}%">' for h in head) + '</colgroup>')
        if overview:
            ow = [5, 19, 7, 10, 37, 8, 14]
            t.append('<colgroup>' + ''.join(f'<col style="width:{w}%">' for w in ow) + '</colgroup>')
        t.append('<thead><tr>' + ''.join(f'<th>{inline(h)}</th>' for h in head) + '</tr></thead><tbody>')
        for r in body:
            t.append('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>')
        t.append('</tbody></table>')
        out.append(''.join(t))
        continue
    if ln.startswith('- '):
        items = []
        while i < len(lines) and lines[i].startswith('- '):
            items.append(f'<li>{inline(lines[i][2:])}</li>')
            i += 1
        out.append('<ul>' + ''.join(items) + '</ul>')
        continue
    if ln.strip() == '':
        i += 1
        continue
    para = []
    while i < len(lines) and lines[i].strip() and not re.match(r'^(#|\||- |```|---$)', lines[i]):
        para.append(inline(lines[i]))
        i += 1
    out.append('<p>' + ' '.join(para) + '</p>')
close_sec()

css = f"""
@page {{ size: A4; margin: 11mm 11mm 13mm 11mm;
  @bottom-right {{ content: "{footer} · trang " counter(page) "/" counter(pages); font: 8pt 'Segoe UI', Arial; color:#555; }} }}
body {{ font-family: 'Segoe UI', Arial, sans-serif; font-size: 9.5pt; line-height: 1.45; color: #000; }}
h1 {{ font-size: 15pt; margin: 0 0 4pt; }}
h2 {{ font-size: 12pt; margin: 8pt 0 4pt; border-bottom: 1.2pt solid #000; padding-bottom: 1pt; }}
h3 {{ font-size: 10.5pt; margin: 0 0 3pt; background: #e8e8e8; padding: 2pt 4pt; }}
p {{ margin: 3pt 0; }}
ul {{ margin: 3pt 0; padding-left: 14pt; }}
li {{ margin: 2pt 0; }}
hr {{ border: 0; border-top: 0.6pt solid #888; margin: 6pt 0; }}
code {{ font-family: Consolas, monospace; font-size: 8.5pt; }}
pre {{ font-family: Consolas, monospace; font-size: 8.5pt; border: 0.6pt solid #888; padding: 4pt; break-inside: avoid; }}
table {{ border-collapse: collapse; width: 100%; margin: 3pt 0 5pt; }}
th, td {{ border: 0.6pt solid #333; padding: 1.5pt 3pt; vertical-align: middle; }}
th {{ background: #f0f0f0; font-size: 8.5pt; font-weight: 600; }}
table.entry td {{ height: 6.1mm; padding: 0 3pt; }}
table.overview td {{ height: 5.5mm; padding: 0.5pt 3pt; }}
table.overview {{ table-layout: fixed; }}
table.entry {{ table-layout: fixed; }}
section.block {{ margin-top: 5pt; }}
h2, h3 {{ break-after: avoid; }}
ul {{ break-inside: avoid; }}
section.keep {{ break-inside: avoid; }}
tr {{ break-inside: avoid; }}
"""
dst.write_text('<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>' + css +
               '</style></head><body>' + '\n'.join(out) + '</body></html>', encoding='utf-8')
