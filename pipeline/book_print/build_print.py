"""Print-ready interiors: 148x210 trim + 3 mm bleed (154x216), mirrored margins, illustration spreads."""
import json, glob, subprocess, sys
from build import CSS, e, A, B
from pypdf import PdfReader

ILL = f"file://{B}/ill"
PCSS = CSS + """
@page{size:154mm 216mm;margin:0}
.page{width:154mm;height:216mm;padding:19mm 17mm 19mm 20mm;break-after:page;page:full}
.page.L{padding:19mm 20mm 19mm 17mm}
.rec{padding:17mm 17mm 19mm 20mm}.rec.L{padding:17mm 20mm 19mm 17mm}
.folio{bottom:11mm;left:20mm;right:17mm}.L .folio{left:17mm;right:20mm}
.rec .corner{top:17mm;right:17mm}
.page.ill{padding:0}.ill img{width:154mm;height:216mm;display:block}
.title{display:flex;flex-direction:column;justify-content:center}
.title h1{font-size:58pt;line-height:.92}.title h1 em{font-style:normal}
.imprint{display:flex;flex-direction:column;justify-content:flex-end;font-size:7.6pt;color:#6b5d4f;line-height:1.55}
.imprint p{margin-bottom:2mm}
.notes h2{font-size:30pt;margin-bottom:6mm}
.notes .ln{border-bottom:1px solid #d9cdb8;height:9.2mm}
.opener h1{font-size:60pt;margin-top:46mm}
.rec.long .ing .x{font-size:7.6pt;line-height:1.3}.rec.long .tools{margin-bottom:2mm}
.opener .sub{font-family:Fira;font-size:10.5pt;max-width:96mm;margin-top:6mm;color:#e9d6c4}
"""


def side(p): return "R" if p % 2 else "L"


def folio(left, right, p, dark=False):
    wm = "wm_light" if dark else "wm_dark"
    return f'<div class="folio"><span>{e(left)}</span><img src="{A}/{wm}.png"><span>{e(right)}</span></div>'


def title_page(t1, t2, acc, p=1):
    return f'''<section class="page title {side(p)}"><img src="{A}/wm_dark.png" style="width:44mm;margin-bottom:16mm">
<h1>{e(t1)}<br><em style="color:{acc}">{e(t2)}</em></h1>
<div class="kicker" style="margin-top:10mm;color:#7a6a5a">KONUŞAN KOKTEYLLER</div></section>'''


def imprint(title, p=2):
    return f'''<section class="page imprint {side(p)}">
<p><b>{e(title)}</b><br>Konuşan Kokteyller</p>
<p>© 2026 Konuşan Kokteyller. Tüm hakları saklıdır. Bu kitabın hiçbir bölümü yayıncının yazılı izni olmadan herhangi bir yolla çoğaltılamaz.</p>
<p>ISBN: ___________________<br>Yayıncı sertifika no: ___________<br>Baskı: _______________________ Matbaası, sertifika no: ________</p>
<p>Birinci baskı: 2026</p>
<p>Bu kitaptaki tarifler 18 yaşından büyükler içindir. Alkollü içki içtiysen araç kullanma. Ölçülü tüket.</p>
<p>instagram.com/konusankokteyller · shopier.com/konusankokteyller</p></section>'''


def ill_page(fn, p):
    return f'<section class="page ill {side(p)}"><img src="{ILL}/{fn}"></section>'


def notes_page(p):
    lines = "".join('<div class="ln"></div>' for _ in range(15))
    return f'<section class="page notes {side(p)}"><div class="kicker">DEFTER</div><h2>NOTLAR</h2>{lines}{folio("", str(p), p)}</section>'


def recipe_html(r, p, cls, label, num, home=False):
    if home:
        ings = "".join(f'<div><span class="a home">{e(a)}</span><span><span class="i">{e(i)}</span>' + (f'<span class="x">{e(x)}</span>' if x else "") + "</span></div>" for a, i, x in r["ing"])
        tools = f'<div class="tools"><b>LAZIM OLANLAR</b> {e(r["tools"])}</div>'
    else:
        ings = "".join(f'<div><span class="a">{e(a)}</span><span><span class="i">{e(i)}</span>' + (f'<span class="x">{e(x)}</span>' if x else "") + "</span></div>" for a, i, x in r["ing"])
        tools = ""
    return f'''<section class="page rec {cls} {side(p)}" data-p="{p}"><img class="corner" src="{A}/wm_dark.png">
<div class="num">{num}</div><h3>{e(r["name"].upper())}</h3><div class="desc">{e(r["desc"])}</div>{tools}
<div class="ing">{ings}</div><div class="lbl">YAPILIŞI</div><div class="meth">{e(r["method"])}</div>
<div class="tip"><div class="lbl">BAR SIRRI</div>{e(r["tip"])}</div>{folio(label, str(p), p)}</section>'''


def book1():
    recs = []
    for f in sorted(glob.glob(f"{B}/out/r*.json")): recs += json.load(open(f))
    recs.sort(key=lambda r: r["n"])
    I = json.load(open(f"{B}/out/intro.json"))
    h = [title_page("100 KLASİK", "KOKTEYL", "#6e1c26", 1), imprint("100 Klasik Kokteyl", 2)]
    h.append('<section class="page lead R"><div class="kicker">MERHABA</div><h2>BU KİTAP<br>NEDEN VAR?</h2>' +
             "".join(f"<p>{e(x)}</p>" for x in I["intro"]) + folio("", "3", 3) + "</section>")
    h.append('<section class="page L"><div class="kicker">KISA REHBER</div><h2>ÖLÇÜLER VE<br>TERİMLER</h2><div class="howto">' +
             "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in I["howto"]) +
             f'</div><p class="note">{e(I["responsible"])}</p>' + folio("", "4", 4) + "</section>")
    for k, chunk in enumerate((recs[:50], recs[50:])):
        p = 5 + k
        items = "".join(f'<a><span class="n">{r["n"]}</span><span class="t">{e(r["name"])}</span><span class="p">{6 + 2 * r["n"]}</span></a>' for r in chunk)
        h.append(f'<section class="page {side(p)}"><div class="kicker">İÇİNDEKİLER</div><h2>{"1–50" if k == 0 else "51–100"}</h2><div class="toc">{items}</div>' + folio("", str(p), p) + "</section>")
    h.append(f'''<section class="page bordo opener R"><div class="kicker" style="color:#f2a082">TARİFLER</div>
<h1>BAR<br>ARKASINDAN<br><span style="color:#f2a082">100 KLASİK</span></h1>
<div class="sub">Her kokteyl bir çift sayfa: solda kendisi, sağda nasıl yapıldığı. Ölçüler, yapılış ve tezgâhın arkasından bar sırları.</div>
<img src="{A}/wm_light_coral.png" style="position:absolute;left:20mm;bottom:19mm;width:36mm"></section>''')
    for r in recs:
        pi, pr = 6 + 2 * r["n"], 7 + 2 * r["n"]
        h.append(ill_page(f"K{r['n']:03d}.jpg", pi))
        cls = "odd" + (" long" if len(r["ing"]) >= 7 else "")
        h.append(recipe_html(r, pr, cls, "100 KLASİK KOKTEYL", f"{r['n']:02d}"))
    h.append(f'<section class="page bordo end L"><img src="{A}/wm_light_coral.png" style="width:40mm;margin-bottom:10mm"><h2 style="font-size:36pt;margin-bottom:6mm">SON SÖZ</h2><p>{e(I["outro"])}</p></section>')
    return "".join(h), 208


GCSS = """
@page{size:154mm 216mm;margin:19mm 17mm 22mm 20mm;background:#f6efe3}
@page :left{margin-left:17mm;margin-right:20mm;@bottom-left{content:counter(page);font-family:Bebas;font-size:10pt;color:#9c8b78;letter-spacing:.08em}}
@page :right{@bottom-right{content:counter(page);font-family:Bebas;font-size:10pt;color:#9c8b78;letter-spacing:.08em}}
@page full{margin:0}
.g-sec{break-before:page}
.g .tipbox,.g dl div,.g tr,.g li{break-inside:avoid}
.g h2{break-after:avoid}
.g{font-size:9.3pt;line-height:1.45}.g p{margin-bottom:2.4mm}.g dl div{margin-bottom:1.8mm}.g .kicker{font-size:10pt}
.g .kicker{color:#4d7a1e}.g dt{color:#4d7a1e!important}.g tr:first-child td{color:#4d7a1e!important}.g-sec h2{font-size:28pt;margin:1mm 0 5mm}
"""


def guide_flow():
    G = json.load(open(f"{B}/out/guide2.json"))
    secs = []
    for sec in G:
        body = ""
        for b in sec["blocks"]:
            t = b[0]
            if t == "p": body += f"<p>{e(b[1])}</p>"
            elif t == "ul": body += "<ul>" + "".join(f"<li>{e(x)}</li>" for x in b[1]) + "</ul>"
            elif t == "ol": body += "<ol>" + "".join(f"<li>{e(x)}</li>" for x in b[1]) + "</ol>"
            elif t == "dl": body += "<dl>" + "".join(f"<div><dt>{e(a)}</dt><dd>{e(d)}</dd></div>" for a, d in b[1]) + "</dl>"
            elif t == "tip": body += f'<div class="tipbox"><b>BAR SIRRI</b>{e(b[1])}</div>'
            elif t == "table": body += "<table>" + "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in row) + "</tr>" for row in b[1]) + "</table>"
        secs.append(f'<section class="g-sec g"><div class="kicker">EVDE KOKTEYL</div><h2>{e(sec["h"].upper())}</h2>{body}</section>')
    return "".join(secs)


def guide(n_front):
    """n_front = pages used by title+imprint+flow (from a first pass)."""
    BN = json.load(open(f"{B}/out/bonus.json"))
    h = [title_page("EVDE", "KOKTEYL", "#4d7a1e", 1), imprint("Evde Kokteyl", 2), guide_flow()]
    p = n_front + 1
    tail = []
    if p % 2 == 0:
        tail.append(notes_page(p)); p += 1
    tail.append(f'''<section class="page dark cover R" style="padding:19mm 17mm 19mm 20mm"><div class="kicker" style="color:#96c446">BONUS</div>
<h1 style="margin-top:8mm">20 KOLAY<br><em>EV TARİFİ</em></h1><div class="sub" style="max-width:100mm">Hepsi mutfağındaki eşyalarla, Türkiye'de kolay bulunan malzemelerle. Ölçüler: 1 shot = 4 cl, 1 yemek kaşığı = 1,5 cl, 1 çay kaşığı = 0,5 cl.</div>
<img class="mug" src="{A}/mug_cream.png"><div class="by">KONUŞAN KOKTEYLLER</div></section>''')
    p += 1
    for r in BN:
        tail.append(ill_page(f"B{r['n']:03d}.jpg", p)); p += 1
        cls = "even" + (" long" if len(r["ing"]) >= 5 or len(r["desc"]) + len(r["method"]) + len(r["tip"]) > 900 else "")
        tail.append(recipe_html(r, p, cls, "EVDE KOKTEYL · BONUS", f"B{r['n']:02d}", home=True)); p += 1
    last_text = ('<p>Bir kavanoz, bir shot bardağı ve bol buz. Bu kitaptaki her şey bundan ibaret. İlk kokteylini yap, tadına bak, ölçüyle oyna. Kokteyl yapmak bir el alışkanlığı; yaptıkça gelişir.</p>'
                 '<p style="margin-top:4mm">Hazır olduğunda 100 Klasik Kokteyl kitabı seni bekliyor: dünyanın en bilinen kokteylleri, tam ölçüleri ve tezgâhın arkasından bar sırlarıyla.</p>'
                 "<p style=\"margin-top:4mm\">Konuşan Kokteyller'de görüşürüz.</p>")
    total_min = p  # p = page number of SON SÖZ
    total = -(-total_min // 8) * 8
    while p < total:
        tail.append(notes_page(p)); p += 1
    tail.append(f'<section class="page dark end {side(p)}"><img src="{A}/wm_light.png" style="width:40mm;margin-bottom:10mm"><h2 style="font-size:36pt;margin-bottom:6mm">SON SÖZ</h2>{last_text}</section>')
    return "".join(h) + "".join(tail), p


CHECK_JS = """<script>
window.addEventListener('load',()=>{const bad=[];document.querySelectorAll('section.page').forEach((s,i)=>{if(s.scrollHeight>s.clientHeight+2)bad.push((s.dataset.p||i)+':'+(s.scrollHeight-s.clientHeight));});
const d=document.createElement('pre');d.id='overflow';d.textContent='OVERFLOW['+bad.join(',')+']';document.body.appendChild(d);});
</script>"""


def render(body, name, css, check=False):
    doc = f"<html><head><meta charset=utf-8><style>{css}</style></head><body>{body}{CHECK_JS if check else ''}</body></html>"
    path = f"{B}/print/{name}.html"
    open(path, "w").write(doc)
    if check:
        out = subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--virtual-time-budget=8000", "--dump-dom", f"file://{path}"], capture_output=True, text=True).stdout
        i = out.find("<pre id=\"overflow\">"); print(name, out[i:i+400])
        return
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={B}/print/{name}.pdf", f"file://{path}"], check=True, capture_output=True)
    n = len(PdfReader(f"{B}/print/{name}.pdf").pages)
    print("wrote", name, n, "pages")
    return n


if __name__ == "__main__":
    import os; os.makedirs(f"{B}/print", exist_ok=True)
    check = "check" in sys.argv
    b1, exp = book1()
    render(b1, "100_Klasik_Kokteyl_BASKI_ic", PCSS, check)
    # guide: first pass to measure the flow part
    front = title_page("EVDE", "KOKTEYL", "#4d7a1e", 1) + imprint("Evde Kokteyl", 2) + guide_flow()
    nf = render(front, "_guide_front", PCSS + GCSS)
    g, last = guide(nf)
    render(g, "Evde_Kokteyl_BASKI_ic", PCSS + GCSS, check)
    print("guide front pages", nf, "expected total", last)
