from pathlib import Path
from zipfile import ZipFile
import shutil
import re

with ZipFile("MOLESAT-Netlify.zip") as z:
    z.extractall("extracted")
pages = list(Path("extracted").rglob("index.html"))
if len(pages) != 1:
    raise RuntimeError("Expected exactly one index.html")
shutil.copytree(pages[0].parent, "public", dirs_exist_ok=True)
p = Path("public/index.html")
s = p.read_text(encoding="utf-8")
old = "Planned fee structure: 3% for holder rewards, 1% for Etchy and 1% for Meteora, subject to confirmation at launch."
new = "<strong>THE MOLE MINES BITCOIN.</strong><br>Every trade carries a 5% fee:<br>3% — BTC rewards for holders.<br>1% — Etchy.<br>1% — Meteora."
s = s.replace(old, new)
s = s.replace("Rewards depend on trading activity and eligibility. No guaranteed returns. The mining mascot is a metaphor, not a claim of operating Bitcoin mining hardware.", "<strong>DIG DEEP. STACK SATS.</strong>")
s = s.replace("The mole digs for Bitcoin. Hold $MOLESAT and take part in the planned trading-fee rewards.", "The mole digs for Bitcoin. Hold $MOLESAT. Stack sats.")
s = s.replace("PRE-LAUNCH · ETCHY", "ETCHY").replace("Pre-launch concept. ", "")
s = re.sub(r"(?i)pre[- ]launch", "", s)
p.write_text(s, encoding="utf-8")
