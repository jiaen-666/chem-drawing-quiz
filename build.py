import json
from pathlib import Path
root = Path(__file__).resolve().parent
data = json.loads((root / 'content.json').read_text(encoding='utf-8'))
questions, images, pages = data
drawings = [q for q in questions if q.get('sol')]
assert all(q.get('steps') for q in drawings)
assert all(not q.get('img') or q['img'] in images for q in questions)
template = (root / 'app.html.in').read_text(encoding='utf-8')
assert template.count('__CONTENT__') == 1
payload = json.dumps(data,ensure_ascii=False,separators=(',',':'))
assert '</script' not in payload.lower()
(root / 'index.html').write_text(template.replace('__CONTENT__',payload),encoding='utf-8')
print(len(questions),len(drawings),sum(len(q['steps']) for q in drawings))

