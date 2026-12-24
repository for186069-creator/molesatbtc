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
from html.parser import HTMLParser
ca = "4x55MSTb7dRQ7xEpqARLfexBrjv5GpBZHCJhGkFkETCH"
url = "https://etchy.fun/rune/" + ca
# Remove the old placeholder contract and purchase controls by replacing their visible content.
s = re.sub(r'(?is)(<[^>]+>\s*)Coming soon(\s*</[^>]+>)', lambda m: m[1]+ca+m[2], s, count=1)
s = re.sub(r'(?is)<(?:button|a)\b[^>]*>\s*Copy\s*</(?:button|a)>', '<button type="button" onclick="navigator.clipboard.writeText(\''+ca+'\').then(()=>this.textContent=\'Copied\')">Copy</button>', s, count=1)
s = re.sub(r'(?is)<(?:button|a|span)\b[^>]*>\s*Buy on Etchy\s*·\s*Coming soon\s*</(?:button|a|span)>', '<a href="'+url+'" target="_blank" rel="noopener">Buy on Etchy</a>', s)
s = re.sub(r'(?is)<(?:button|a|span)\b[^>]*>\s*X\s*·\s*Coming soon\s*</(?:button|a|span)>', '<a href="https://x.com/MOLESATBTC" target="_blank" rel="noopener">X</a>', s)
# Put a prominent contract and direct link immediately after the header.
top = '<section style="max-width:900px;margin:16px auto;padding:14px;text-align:center;border:1px solid #8a672a;border-radius:12px"><strong style="color:#f5b942">ETCHY CONTRACT</strong><div style="overflow-wrap:anywhere;margin:10px 0;font-family:monospace">'+ca+'</div><button type="button" onclick="navigator.clipboard.writeText(\''+ca+'\').then(()=>this.textContent=\'Copied\')">Copy</button><div style="margin-top:12px"><a style="color:#f5b942" href="'+url+'" target="_blank" rel="noopener">View MOLESAT on Etchy</a></div></section>'
if "</header>" in s:
    s = s.replace("</header>", "</header>"+top, 1)
else:
    s = re.sub(r'(?i)<body[^>]*>', lambda m: m[0]+top, s, count=1)
p.write_text(s, encoding="utf-8")
