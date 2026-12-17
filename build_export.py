"""Build export/doom-countdown.html: one file with the four photos inside it.

Run: python3 build_export.py
"""
import base64, json, pathlib

root = pathlib.Path(__file__).parent
html = (root / "index.html").read_text()
photos = json.loads((root / "photos.json").read_text())
embed = {k: "data:image/jpeg;base64," + base64.b64encode((root / v).read_bytes()).decode()
         for k, v in photos.items()}
marker = "const EMBED={};"
assert html.count(marker) == 1
html = html.replace(marker, "const EMBED=" + json.dumps(embed) + ";")
out = root / "export" / "doom-countdown.html"
out.parent.mkdir(exist_ok=True)
out.write_text(html)
print(f"wrote {out} ({out.stat().st_size // 1024} KB)")
