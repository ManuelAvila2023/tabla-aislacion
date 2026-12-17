#!/usr/bin/env python3
"""Genera /consulta/ (solo Buscar y Totales) a partir de /material/index.html.
Correr después de cada cambio en material/index.html."""
import json, shutil, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src, dst = root / 'material', root / 'consulta'
dst.mkdir(exist_ok=True)
s = (src / 'index.html').read_text()
def R(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
R('<meta charset="utf-8">', '<meta charset="utf-8">\n<script>window.SOLO_VER = true;</script>')
R('<title>Inventario de Material</title>', '<title>Material · Consulta</title>')
R('<meta name="apple-mobile-web-app-title" content="Material">', '<meta name="apple-mobile-web-app-title" content="Consulta">')
R('<h1>Material</h1>', '<h1>Material · Consulta</h1>')
(dst / 'index.html').write_text(s)
m = json.loads((src / 'manifest.webmanifest').read_text())
m.update(name='Material · Consulta', short_name='Consulta', description='Consulta del inventario de material: buscar y totales.')
(dst / 'manifest.webmanifest').write_text(json.dumps(m, ensure_ascii=False, indent=1))
for f in src.glob('*.png'): shutil.copy(f, dst / f.name)
print('ok', dst)
