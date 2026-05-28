import subprocess, re
from pathlib import Path

def md_to_html(path):
    r = subprocess.run(["pandoc", "-f", "markdown", "-t", "html", "--no-highlight", str(path)], capture_output=True, check=True)
    return r.stdout.decode("utf-8").strip()

l = md_to_html(Path(r"/doc/udhr/medzhuslavica/pol_latn.md"))
r = md_to_html(Path(r"/doc/udhr/purified/pol_latn.md"))

with open(r"/doc/udhr/pdf/pol_structure.txt", "w", encoding="utf-8") as out:
    for name, html in [("Left (Medzhuslavica PL)", l), ("Right (Purified PL)", r)]:
        hrs = html.count("<hr")
        ps = re.findall(r"<p[^>]*>.*?</p>", html, re.DOTALL)
        strongs = [p for p in ps if "<strong>" in p]
        out.write(f"\n=== {name} ===\n")
        out.write(f"hrs={hrs}, total p={len(ps)}, strong p={len(strongs)}\n")
        for i, s in enumerate(strongs):
            txt = re.sub(r"<[^>]+>", "", s).strip()
            out.write(f"  {i+1}. {txt[:70]}\n")
        
        # Also count all block elements
        blocks = re.findall(r'(<h[1-6][^>]*>.*?</h[1-6]>|<p[^>]*>.*?</p>|<hr\s*/?>|<o[lu][^>]*>.*?</o[lu]>|<li>.*?</li>)', html, re.DOTALL)
        out.write(f"Total blocks: {len(blocks)}\n")
