import subprocess
import re
import sys
from pathlib import Path

BASE = Path(r"/")
DOC = BASE / "doc" / "udhr"

LANG = sys.argv[1] if len(sys.argv) > 1 else "isl"
RIGHT_LABEL_ARG = sys.argv[2] if len(sys.argv) > 2 else None
LEFT_LABEL_ARG = sys.argv[3] if len(sys.argv) > 3 else None

LEFT_LABEL_DEFAULT = "Med\u017euslavica \u2014 transliteracija v Unicode"
RIGHT_LABEL_DEFAULT = "Med\u017euslovjansky \u2014 iz\u010di\u0161\u010dena versija"

OUT_BUF = []

def die(msg, lang):
    OUT_BUF.append("Error: " + msg)
    (BASE / f"udhr_{lang}.log").write_text("\n".join(OUT_BUF), encoding="utf-8")
    sys.exit(1)

def resolve_paths(lang):
    pur_latn = DOC / "purified" / f"{lang}_latn.md"
    pur_cyrl = DOC / "purified" / f"{lang}_cyrl.md"
    med_latn = DOC / "medzhuslavica" / f"{lang}_latn.md"
    med_cyrl = DOC / "medzhuslavica" / f"{lang}_cyrl.md"
    if pur_latn.exists() and med_latn.exists():
        return pur_latn, med_latn, "latn"
    if pur_cyrl.exists() and med_cyrl.exists():
        return pur_cyrl, med_cyrl, "cyrl"
    if pur_latn.exists():
        die(f"{lang}: medzhuslavica latn missing", lang)
    if pur_cyrl.exists():
        die(f"{lang}: medzhuslavica cyrl missing", lang)
    die(f"{lang}: no purified file found", lang)

def md_to_html(path):
    result = subprocess.run(
        ["pandoc", "-f", "markdown", "-t", "html", "--no-highlight", str(path)],
        capture_output=True, check=True
    )
    return result.stdout.decode("utf-8").strip()

SECTION_PATTERNS = {
    "bel": r"^(?:Прадмова|Артыкул\s+\d+)$",
    "bos": r"^(?:Preambula|Član\s+\d+\.?)$",
    "bul": r"^(?:УВОД|Член\s+\d+)$",
    "ces": r"^(?:Úvod|Článek\s+\d+)$",
    "chu": r"^(?:Пре.+д̾словіе|Чле́нъ\s+\d+\.)$",
    "cnr": r"^(?:Uvod$|Član\s+\d+\.)",
    "hrv": r"^(?:Uvod$|Člen\s+\d+\.)",
    "isl": r"^(?:Predslovje|Členok\s+\d+\.)$",
    "mkd": r"^(?:Увод|Член\s+\d+)$",
    "pol": r"^(?:Wstęp|Ustęp\s+\d+)$",
    "rus": r"^(?:ПРЕДСЛОВИЕ|Статья\s+\d+)$",
    "slk": r"^(?:Preambula|Článok\s+\d+)$",
    "slv": r"^(?:Uvod|\d+\.\s*člen)$",
    "srp": r"^(?:Predgovor|Увод|Član\s+\d+\.?|Члан\s+\d+\.?)$",
    "ukr": r"^(?:Передмова|Стаття\s+\d+)$",
}

BLOCK_RE = r'(<h[1-6][^>]*>.*?</h[1-6]>|<p[^>]*>.*?</p>|<hr\s*/?>|<o[lu][^>]*>.*?</o[lu]>|<li>.*?</li>)'

CSS = """
  @page { size: A4 landscape; margin: 10mm 12mm; }
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    font-family: 'Segoe UI', 'Arial', sans-serif;
    font-size: 18pt; line-height: 1.35; color: #000;
  }
  .row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10mm;
    break-inside: avoid;
    page-break-inside: avoid;
  }
  .cell { overflow: hidden; }
  .cell h1 { font-size: 22pt; margin-bottom: 4pt; text-align: center; }
  .cell h2 { font-size: 20pt; margin-top: 6pt; margin-bottom: 2pt; }
  .cell h3 { font-size: 18pt; margin-top: 5pt; margin-bottom: 2pt; }
  .cell p  { margin-bottom: 3pt; text-align: justify; }
  .cell hr { border: none; border-top: 1px solid #999; margin: 4pt 0; }
  .column-label {
    font-size: 14pt; text-align: center; margin-bottom: 6pt;
    color: #555; font-style: italic;
  }
"""

def is_section_start(block, lang):
    txt = re.sub(r'<[^>]+>', '', block).strip()
    pat = SECTION_PATTERNS.get(lang, r"^(?:Wstęp|Ustęp\s+\d+)$")
    return bool(re.match(pat, txt, re.UNICODE))

def group_sections(blocks, lang, indices=None):
    if indices is not None:
        sections = []
        start = 0
        for idx in indices:
            sections.append("".join(blocks[start:idx]))
            start = idx
        sections.append("".join(blocks[start:]))
        return sections
    sections = []
    current = []
    for b in blocks:
        if is_section_start(b, lang) and current:
            sections.append("".join(current))
            current = [b]
        else:
            current.append(b)
    if current:
        sections.append("".join(current))
    return sections

def process_one(lang, left_label=None, right_label=None):
    global OUT_BUF
    OUT_BUF.append(f"\n--- {lang} ---")
    PURIFIED, MEDZHUSLAVICA, script = resolve_paths(lang)
    OUTPUT = BASE / f"udhr_{lang}.pdf"

    if left_label is None:
        left_label = LEFT_LABEL_DEFAULT
    if right_label is None:
        right_label = RIGHT_LABEL_DEFAULT if script == "latn" else "Original: cyrillica"

    right_html = md_to_html(PURIFIED)
    left_html = md_to_html(MEDZHUSLAVICA)

    left_blocks = [b.strip() for b in re.findall(BLOCK_RE, left_html, re.DOTALL)]
    right_blocks = [b.strip() for b in re.findall(BLOCK_RE, right_html, re.DOTALL)]

    OUT_BUF.append(f"Left blocks: {len(left_blocks)}, Right blocks: {len(right_blocks)}")

    right_section_indices = []
    for i, b in enumerate(right_blocks):
        if is_section_start(b, lang):
            right_section_indices.append(i)

    right_sections = group_sections(right_blocks, lang)
    left_sections = group_sections(left_blocks, lang, right_section_indices)

    OUT_BUF.append(f"Left sections: {len(left_sections)}, Right sections: {len(right_sections)}")
    for i, (ls, rs) in enumerate(zip(left_sections, right_sections)):
        lh = re.sub(r'<[^>]+>', '', ls[:80]).strip()[:50]
        rh = re.sub(r'<[^>]+>', '', rs[:80]).strip()[:50]
        OUT_BUF.append(f"  {i+1}. L: {repr(lh)}  |  R: {repr(rh)}")

    if len(left_sections) == 32 and len(right_sections) == 32:
        rows = ""
        for lb, rb in zip(left_sections, right_sections):
            rows += f'<div class="row">\n  <div class="cell">{lb}</div>\n  <div class="cell">{rb}</div>\n</div>\n'
    else:
        OUT_BUF.append(f"Section count {len(left_sections)}/{len(right_sections)} != expected 32, using block-level pairing.")
        min_len = min(len(left_blocks), len(right_blocks))
        rows = ""
        for i in range(min_len):
            rows += f'<div class="row">\n  <div class="cell">{left_blocks[i]}</div>\n  <div class="cell">{right_blocks[i]}</div>\n</div>\n'

    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>{CSS}</style>
</head>
<body>
<div class="column-label">{left_label} &mdash; {right_label}</div>
{rows}
</body>
</html>"""

    html_path = BASE / f"udhr_{lang}_temp.html"
    html_path.write_text(html_content, encoding="utf-8")
    OUT_BUF.append(f"HTML written to {html_path}")

    edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    OUT_BUF.append("Generating PDF with Edge headless...")
    result = subprocess.run([
        edge, "--headless", "--disable-gpu",
        "--no-pdf-header-footer",
        "--print-to-pdf=" + str(OUTPUT),
        "file:///" + str(html_path.as_posix())
    ], capture_output=True, text=True, timeout=120)

    if result.returncode != 0:
        err = result.stderr.strip()
        if err:
            OUT_BUF.append("Warning: " + err)

    if OUTPUT.exists():
        OUT_BUF.append(f"PDF generated: {OUTPUT}")
        OUT_BUF.append(f"Size: {OUTPUT.stat().st_size // 1024} KB")
    else:
        die(f"PDF not created for {lang}", lang)

    html_path.unlink(missing_ok=True)

ALL_LANGS = ["bel","bos","bul","ces","chu","cnr","hrv","isl","mkd","pol","rus","slk","slv","srp","ukr"]

if LANG == "all":
    for lang in ALL_LANGS:
        try:
            process_one(lang)
        except SystemExit:
            pass
else:
    process_one(LANG, LEFT_LABEL_ARG, RIGHT_LABEL_ARG)

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
OUT_BUF.append("\nAll done!")
LOG = BASE / f"udhr_{LANG}.log"
LOG.write_text("\n".join(OUT_BUF), encoding="utf-8")
for line in OUT_BUF:
    print(line)
