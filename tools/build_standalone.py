#!/usr/bin/env python3
"""index.html + css + js + 폰트를 파일 하나(dist/todottodot.html)로 합칩니다.
더블클릭으로 바로 열거나, 메신저·미리보기로 공유할 때 쓰는 실행판입니다.
사용법: python3 tools/build_standalone.py
"""
import base64
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

css = (ROOT / 'css/style.css').read_text(encoding='utf-8')
for font in ['Galmuri11-Bold.woff2', 'Galmuri11.woff2']:
    b64 = base64.b64encode((ROOT / 'assets/fonts' / font).read_bytes()).decode()
    css = css.replace(f"url('../assets/fonts/{font}')", f"url(data:font/woff2;base64,{b64})")

js = ''.join((ROOT / 'js' / f).read_text(encoding='utf-8') + '\n' for f in ['i18n.js', 'sprites.js', 'app.js'])

html = (ROOT / 'index.html').read_text(encoding='utf-8')
html = html.replace('<link rel="stylesheet" href="css/style.css">', '<style>' + css + '</style>')
html = re.sub(r'\s*<script src="js/[^"]+"></script>', '', html)
html = html.replace('</body>', '<script>' + js + '</script>\n</body>')

out = ROOT / 'dist/todottodot.html'
out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding='utf-8')
print(f'wrote {out} ({out.stat().st_size // 1024} KB)')
