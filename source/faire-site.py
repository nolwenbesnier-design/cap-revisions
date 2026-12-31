"""Prépare à la racine du dépôt la version en ligne, avec compte par e-mail."""
import shutil
from pathlib import Path

ici = Path(__file__).resolve().parent
page = (ici / 'index.html').read_text(encoding='utf-8')
assert page.count('\n<script>\n') == 1
page = page.replace('\n<script>\n', '\n<script src="supabase.js"></script>\n<script src="config.js"></script>\n<script>\n')
(ici.parent / 'index.html').write_text(page, encoding='utf-8')
shutil.copy(ici / 'programme.json', ici.parent / 'programme.json')
