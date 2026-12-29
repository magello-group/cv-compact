"""Kortar ett Magello-CV.

inspect <cv.pdf>              skriver ut text och lägen, sparar logotyper
build <config.json>           bygger det kortade CV:t, komprimerat
compress <in.pdf> <ut.pdf>    minskar bara filstorleken, sidorna ändras inte
"""
import html, json, os, re, shutil, subprocess, sys
from pathlib import Path
import pymupdf

LEFT = (84, 122)      # logotypernas kolumn i punkter
BODY = (72, 768)      # ytan mellan symbolen och sidfoten i punkter
PX = 96 / 72
WORK = Path("arbete")


def chrome():
    names = ["google-chrome", "chromium", "chromium-browser", "chrome", "msedge", "microsoft-edge"]
    paths = [os.environ.get("CHROME"), *map(shutil.which, names),
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
             "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
             r"C:\Program Files\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]
    for p in paths:
        if p and Path(p).exists():
            return p
    sys.exit("Hittar varken Chrome, Edge eller Chromium. Sätt miljövariabeln CHROME.")


def logos(page):
    """Hittar färgade ytor i vänsterkolumnen som inte är text."""
    pix = page.get_pixmap(dpi=144, colorspace=pymupdf.csRGB, clip=(LEFT[0], BODY[0], LEFT[1], BODY[1]))
    words = [w for w in page.get_text("words") if w[0] < LEFT[1] and w[2] > LEFT[0]]
    runs, start, last = [], None, None
    for y in range(pix.height):
        line = pix.samples[y * pix.stride:y * pix.stride + pix.width * 3]
        pt = BODY[0] + y / 2
        ink = min(line) < 235 and not any(w[1] - 1 <= pt <= w[3] + 1 for w in words)
        if ink:
            start, last = (pt if start is None else start), pt
        elif start is not None and pt - last > 4:
            runs.append((start, last)); start = None
    if start is not None:
        runs.append((start, last))
    return [r for r in runs if r[1] - r[0] > 2]


def save(doc, dst):
    """Sparar så litet som möjligt. Bilder över 220 dpi räknas om till 150 dpi, vilket räcker för skärm och utskrift."""
    doc.rewrite_images(dpi_threshold=220, dpi_target=150, quality=85, bitonal=False)
    doc.subset_fonts()
    doc.save(dst, garbage=4, deflate=True, deflate_images=True, deflate_fonts=True, use_objstms=1)


def size(path):
    n = Path(path).stat().st_size
    return f"{n / 1e6:.1f} MB" if n >= 1e6 else f"{n / 1e3:.0f} kB"


def protect(src, dst):
    if Path(src).resolve() == Path(dst).resolve() or (Path(dst).exists() and Path(src).samefile(dst)):
        sys.exit("Välj ett annat filnamn för resultatet, originalet ska inte skrivas över.")


def clean(doc):
    """Tar bort sådant som inte syns men följer med filen: kommentarer, bilagor, skript och metadata utom titeln."""
    title = (doc.metadata or {}).get("title") or ""
    notes = 0
    for page in doc:
        for annot in list(page.annots()):
            page.delete_annot(annot)
            notes += 1
    files = doc.embfile_names()
    for name in files:
        doc.embfile_del(name)
    doc.scrub(attached_files=True, embedded_files=True, javascript=True, metadata=True, xml_metadata=True, clean_pages=False,
              hidden_text=False, redactions=False, remove_links=False, reset_fields=False, reset_responses=False, thumbnails=True)
    doc.set_metadata({"title": title})
    if notes or files:
        print(f"Borttaget: {notes} kommentarer och markeringar, {len(files)} bilagor")


def compress(src, dst):
    protect(src, dst)
    doc = pymupdf.open(src)
    clean(doc)
    before = [p.get_text() for p in doc]
    save(doc, dst)
    if [p.get_text() for p in pymupdf.open(dst)] != before:
        sys.exit("FEL: texten ändrades vid komprimeringen. Använd originalet.")
    if Path(dst).stat().st_size >= Path(src).stat().st_size:
        print("Filen gick inte att göra mindre.")
    print(f"{Path(dst).name}: {size(src)} -> {size(dst)}, {len(before)} sidor")


def inspect(src):
    (WORK / "logotyper").mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(src)
    for n, page in enumerate(doc, 1):
        print(f"\n===== SIDA {n} av {len(doc)} =====")
        lines = [(l["bbox"], "".join(s["text"] for s in l["spans"]).strip())
                 for b in page.get_text("dict")["blocks"] if b["type"] == 0 for l in b["lines"]]
        for box, text in sorted(lines, key=lambda t: (round(t[0][1]), t[0][0])):
            if text:
                print(f"y {box[1]:5.0f}-{box[3]:<5.0f} x {box[0]:4.0f}  {text}")
        for y0, y1 in logos(page):
            name = WORK / "logotyper" / f"s{n:02d}-y{y0:.0f}.png"
            page.get_pixmap(dpi=400, clip=(LEFT[0], y0 - 1, LEFT[1], y1 + 1)).save(name)
            print(f"LOGOTYP y {y0:.0f}-{y1:.0f}  {name.as_posix()}")


def number_box(page):
    """Rutan runt sidnumret, till exempel 7 (23)."""
    words = page.get_text("words")
    for a, b in zip(words, words[1:]):
        if a[1] > 760 and a[4].isdigit() and re.fullmatch(r"\(\d+\)", b[4]) and abs(a[1] - b[1]) < 3:
            return pymupdf.Rect(a[:4]) | pymupdf.Rect(b[:4])
    sys.exit(f"Hittar inget sidnummer på originalsida {page.number + 1}.")


def erase(page, *rects):
    """Tar bort innehållet på riktigt, så att det inte går att söka fram."""
    for r in rects:
        page.add_redact_annot(r, fill=(1, 1, 1))
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_REMOVE, graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED)


CSS = """
@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0}
body{font-family:Roboto,Arial,sans-serif;color:#000;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{position:relative;width:794px;height:1122px;overflow:hidden;break-after:page}
.page:last-child{break-after:auto}
.flow{position:absolute;left:113px;width:605px}
h2{font:500 25px 'Roboto Condensed',Arial,sans-serif;color:#E02B86;margin:0 0 6px}
.lead{font-size:13px;color:#7f7f7f;margin:0 0 26px}
.row{display:grid;grid-template-columns:146px minmax(0,1fr);padding-bottom:15px}
.logo{width:32px;height:34px;display:flex;align-items:center}
.logo img{max-width:32px;max-height:32px}
.ini{width:32px;height:32px;border-radius:50%;background:#F5ECEC;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:500;color:#7a5a62}
.head{display:flex;justify-content:space-between;align-items:baseline;gap:12px;font-size:14px;line-height:1.4}
.cust{color:#E02B86}.role{font-weight:500}.sep{color:#b4b4b4;margin:0 5px}
.when{font-size:12.5px;color:#7f7f7f;white-space:nowrap}.what{font-size:13.5px;line-height:1.45;margin-top:2px}
.sec{padding-bottom:30px}:not(.sec)+.sec{margin-top:24px}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:13.5px;margin-top:14px}
th,td{padding:9px 8px;text-align:left}th{background:#E2D6D6;font-weight:500;height:34px}
tr:nth-child(odd) td{background:#F7F3F3}td:first-child{font-weight:500}
.tags{display:flex;flex-wrap:wrap;gap:6px 8px;margin-top:14px}.tags span{background:#F7F3F3;font-size:13.5px;padding:2px 9px}
.note{font-size:9px;font-style:italic;color:#7f7f7f}
.num{position:absolute;font-size:8.7px;line-height:1.17;color:#999;white-space:nowrap}
"""
JS = """
document.fonts.ready.then(()=>{
 const C=CFG,src=document.getElementById('src'),out=document.getElementById('out');let flow,made=0,limit;
 const fresh=top=>{const p=document.createElement('section');p.className='page';flow=document.createElement('div');
  flow.className='flow';flow.style.top=top+'px';limit=1010-top;p.append(flow);out.append(p);made++};
 fresh(C.cut||118);
 for(const b of [...src.children]){flow.append(b);
  if(flow.offsetHeight-parseFloat(getComputedStyle(b).paddingBottom)>limit&&flow.children.length>1){fresh(118);flow.append(b)}
  if(flow.offsetHeight-parseFloat(getComputedStyle(b).paddingBottom)>limit)document.title='FOR-HOG'}
 src.remove();
 const total=C.keep+made-(C.cut?1:0)+C.end;
 const nums=[];for(let i=1;i<=C.keep;i++)nums.push(i);
 for(let i=1;i<=total-C.keep;i++)nums.push(C.keep+i);
 for(const n of nums){const p=document.createElement('section');p.className='page';
  const d=document.createElement('div');d.className='num';d.style.left=C.x+'px';d.style.top=C.y+'px';d.textContent=n+' ('+total+')';p.append(d);out.append(p)}
});
"""


def build(cfg_path):
    cfg = json.loads(Path(cfg_path).read_text(encoding="utf-8"))
    base = Path(cfg_path).resolve().parent
    protect(base / cfg["original"], base / cfg["output"])
    src = pymupdf.open(base / cfg["original"])
    keep, cut, end = cfg["keep_pages"], cfg.get("cut_y"), cfg.get("end_pages", [])
    e = html.escape

    def row(r):
        if r.get("logo"):
            logo = base / r["logo"]
            if not logo.exists():
                sys.exit(f"Logotypen saknas: {logo}")
            mark = f'<img src="{logo.as_uri()}">'
        else:
            mark = f'<div class="ini">{e(r["initials"])}</div>'
        return (f'<div class="row"><div class="logo">{mark}</div><div><div class="head"><span>'
                f'<span class="cust">{e(r["customer"])}</span><span class="sep">·</span><span class="role">{e(r["role"])}</span>'
                f'</span><span class="when">{e(r["period"])}</span></div><div class="what">{e(r["what"])}</div></div></div>')

    rows = [row(r) for r in cfg["rows"]]
    blocks = [f'<div><h2>{e(cfg["heading"])}</h2><p class="lead">{e(cfg["lead"])}</p>{rows[0]}</div>', *rows[1:]]
    for s in cfg.get("sections", []):
        body = ""
        if s.get("table"):
            body = "<table>" + "".join(
                "<tr>" + "".join(f"<{t}>{e(c)}</{t}>" for c in line) + "</tr>"
                for i, line in enumerate(s["table"]) for t in ["td" if i else "th"]) + "</table>"
        if s.get("tags"):
            body += '<div class="tags">' + "".join(f"<span>{e(t)}</span>" for t in s["tags"]) + "</div>"
        blocks.append(f'<div class="sec"><h2>{e(s["title"])}</h2>{body}</div>')
    if cfg.get("note"):
        blocks.append(f'<div class="note">{e(cfg["note"])}</div>')

    box = number_box(src[1])
    js = JS.replace("CFG", json.dumps({"keep": keep, "end": len(end), "cut": (cut + 25) * PX if cut else 0,
                                       "x": box.x0 * PX, "y": box.y0 * PX}))
    WORK.mkdir(exist_ok=True)
    page_html, layer_pdf = WORK / "lager.html", WORK / "lager.pdf"
    page_html.write_text(
        '<!DOCTYPE html><html lang="sv"><meta charset="utf-8"><title>ok</title><link rel="stylesheet" href="https://fonts.googleapis.com/'
        'css2?family=Roboto:ital,wght@0,400;0,500;1,400&family=Roboto+Condensed:wght@500&display=block">'
        f'<style>{CSS}</style><body><div id="out"></div><div id="src" class="flow">{"".join(blocks)}</div><script>{js}</script></body></html>',
        encoding="utf-8")
    layer_pdf.unlink(missing_ok=True)
    subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=15000",
                    f"--print-to-pdf={layer_pdf.resolve()}", page_html.resolve().as_uri()], check=True, capture_output=True, timeout=120)
    layer = pymupdf.open(layer_pdf)
    if layer.metadata.get("title") == "FOR-HOG":
        sys.exit("Ett block är högre än en sida. Dela upp den tabellen eller tagglistan i flera sections.")

    # Lagret innehåller först innehållssidorna och sedan ett sidnummer per färdig sida.
    # content + total = len(layer) och total = keep + content - (1 om cut) + end
    content = (len(layer) - keep - len(end) + (1 if cut else 0)) // 2
    total = len(layer) - content
    out = pymupdf.open()
    out.insert_pdf(src, to_page=keep - 1)
    new = content - (1 if cut else 0)
    for _ in range(new):                      # sida 2 är mall: symbol och sidfot behålls
        out.insert_pdf(src, from_page=1, to_page=1)
        erase(out[-1], pymupdf.Rect(0, BODY[0], 596, BODY[1]))
    for n in end:
        out.insert_pdf(src, from_page=n - 1, to_page=n - 1)
    if cut:
        erase(out[keep - 1], pymupdf.Rect(0, cut, 596, BODY[1]))
    for i, page in enumerate(out):
        erase(page, number_box(page))
        page.show_pdf_page(page.rect, layer, content + i)
        k = i - keep + (1 if cut else 0)
        if 0 <= k < content:
            page.show_pdf_page(page.rect, layer, k)
    clean(out)
    out.set_metadata({"title": cfg.get("title", "")})
    out.set_toc([])
    dst = base / cfg["output"]
    save(out, dst)

    # Kontroller
    done = pymupdf.open(dst)
    bad = [i for i, p in enumerate(done, 1) if not re.search(rf"\b{i}\s*\({total}\)", p.get_text())]
    text = re.sub(r"\s+", " ", " ".join(p.get_text() for p in done))
    lost = [r["customer"] for r in cfg["rows"] if r["customer"] not in text or r["what"] not in text]
    left = [t for t in cfg.get("must_be_gone", []) if t in text]
    shots = WORK / "granskning"
    shutil.rmtree(shots, ignore_errors=True); shots.mkdir()
    for i, p in enumerate(done, 1):
        p.get_pixmap(dpi=90).save(shots / f"sida-{i:02d}.png")
    print(f"{dst.name}: {len(src)} -> {len(done)} sidor, {size(base / cfg["original"])} -> {size(dst)}. Granska bilderna i {shots}")
    print("Fel sidnummer:", bad or "inga", "| Rader som saknas:", lost or "inga", "| Gammal text kvar:", left or "ingen")
    if bad or lost or left or len(done) != total:
        sys.exit("FEL: rätta felen ovan innan filen lämnas över.")
    if total > 10:
        print(f"ÖVER 10 SIDOR ({total}): lämna över filen och fråga om CV:t ska kompakteras mer, och hur.")


if __name__ == "__main__":
    commands = {"inspect": (inspect, 1), "build": (build, 1), "compress": (compress, 2)}
    command, count = commands.get(sys.argv[1] if len(sys.argv) > 1 else "", (None, 0))
    if not command or len(sys.argv) != 2 + count:
        sys.exit(__doc__)
    command(*sys.argv[2:])
