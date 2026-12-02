"""Genera vuelos_retrasos.pdf = portada (LaTeX) + notebook ejecutado (HTML -> PDF con Chromium).
Uso: python construir_pdf.py https://github.com/USUARIO/REPO
Requiere: nbconvert, playwright (chromium), pypdf, pdflatex."""
import subprocess, sys, pathlib
from playwright.sync_api import sync_playwright
from pypdf import PdfWriter, PdfReader
repo = sys.argv[1] if len(sys.argv) > 1 else "(repositorio pendiente)"
raiz = pathlib.Path(__file__).parent.resolve()
tmp = raiz / "_build"; tmp.mkdir(exist_ok=True)
# 1) portada
tex = (raiz/"portada/portada.tex").read_text().replace("REPO_URL", repo.replace("_", r"\_").replace("#", r"\#"))
(tmp/"portada.tex").write_text(tex)
subprocess.run(["cp", str(raiz/"portada/upq_logo.png"), str(tmp)], check=True)
for _ in range(2):
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "portada.tex"], cwd=tmp, check=True, capture_output=True)
# 2) notebook -> html con css de ajuste de línea -> pdf
subprocess.run(["jupyter", "nbconvert", "--to", "html", "--template", "classic", "--output-dir", str(tmp),
                str(raiz/"vuelos_retrasos.ipynb")], check=True, capture_output=True)
css = """<style>
pre, code, .highlight pre, div.output_area pre, div.input_area pre {white-space: pre-wrap !important; word-break: break-all !important; font-size: 8.5px !important; line-height: 1.25 !important;}
div.output_area pre {font-size: 8px !important;}
div.prompt {min-width: 0 !important; width: 0 !important; display:none !important;}
div.cell, div.inner_cell {break-inside: auto;} h1,h2,h3 {break-after: avoid;}
div.output_wrapper, div.output {break-inside: avoid;}
body {font-size: 11px !important;} .container {width: 100% !important; margin: 0 !important;}
</style>"""
html = (tmp/"vuelos_retrasos.html").read_text().replace("</head>", css + "</head>")
(tmp/"nb.html").write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto((tmp/"nb.html").as_uri()); pg.wait_for_timeout(1500)
    pg.pdf(path=str(tmp/"nb.pdf"), format="Letter", print_background=True,
           margin={"top": "1.6cm", "bottom": "1.6cm", "left": "1.6cm", "right": "1.6cm"})
    b.close()
# 3) unir
w = PdfWriter()
for f in ("portada.pdf", "nb.pdf"):
    for pag in PdfReader(str(tmp/f)).pages: w.add_page(pag)
w.write(str(raiz/"vuelos_retrasos.pdf"))
print("OK ->", raiz/"vuelos_retrasos.pdf", "| páginas:", len(w.pages))
