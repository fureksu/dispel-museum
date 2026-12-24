#!/usr/bin/env python3
"""Website contents / Animated GIFs: the animations of the game as listed on the Animation page of the
Abalon Studio Dispel site (archives/abalonet/dispel/di_animation.htm).

For every GIF the script checks whether the restored Polish fan site (archives/prv/ani/) has a copy with the
same name (minus the "_s" suffix) and whether it is byte-for-byte identical, and records that as the item's
"sources". The images are referenced in place (Abalon copy), not duplicated.
Safe to re-run: the whole "website" category is rebuilt.
"""
import hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AB = ROOT / 'archives' / 'abalonet' / 'dispel'
PRV = ROOT / 'archives' / 'prv' / 'ani'
PAGE = AB / 'di_animation.htm'
JSON = ROOT / 'assets' / 'gallery.json'
CAT, ROOT_GROUP = 'website', 'Animated GIFs'
SECTIONS = {'monster': 'Monsters', 'party': 'Party', 'sprit_king': 'Spirit kings'}  # folder -> label
CATEGORY = {'id': CAT, 'name': {'pl': 'Zawartość stron', 'en': 'Website contents', 'ko': '웹사이트 콘텐츠'}}

DESC = {
    'text': {
        'pl': 'Animowane gify postaci, potworów i królów duchów z gry, pochodzące ze strony „Animation” oficjalnej '
              'witryny Dispel studia Abalon (di_animation.htm). Odtworzona polska strona fanowska dispel.rpg.prv '
              'zawierała gify o tych samych nazwach co pliki ze strony Abalon (z dokładnością do przyrostka „_s”), '
              'a dziesięć z nich jest bajt w bajt identycznych z oryginałami Abalon. Jest więc skrajnie '
              'prawdopodobne, że dzięki polskiej stronie fanowskiej udało się odtworzyć oryginalną stronę twórców.',
        'en': "Animated GIFs of the game's characters, monsters and spirit kings, taken from the Animation page of "
              "Abalon Studio's official Dispel website (di_animation.htm). The restored Polish fan site "
              "dispel.rpg.prv contained GIFs with the same names as the files on the Abalon site (apart from the "
              "\"_s\" suffix), and ten of them are byte-for-byte identical to Abalon's originals. It is therefore "
              "extremely probable that the Polish fan site made it possible to restore the developer's original "
              "website.",
        'ko': '게임의 캐릭터, 몬스터, 정령왕을 담은 애니메이션 GIF로, Abalon Studio 공식 Dispel 웹사이트의 Animation '
              '페이지(di_animation.htm)에서 가져왔습니다. 복원된 폴란드 팬 사이트 dispel.rpg.prv에는 Abalon 사이트의 '
              '파일과 이름이 같은 GIF(접미사 "_s" 제외)가 들어 있었고, 그중 10개는 Abalon 원본과 바이트 단위로 '
              '완전히 일치합니다. 따라서 폴란드 팬 사이트 덕분에 개발사의 원래 웹사이트를 복원할 수 있었을 '
              '가능성이 매우 높습니다.',
    },
}

def md5(p):
    return hashlib.md5(p.read_bytes()).hexdigest()

def main():
    html = PAGE.read_text(encoding='utf-8', errors='replace')
    refs = re.findall(r'src="(img/animation/([^/"]+)/([^"/]+_s\.gif))"', html, re.I)
    items, seen = [], set()
    for rel, folder, fname in refs:
        if rel in seen or folder not in SECTIONS:
            continue
        seen.add(rel)
        path = AB / rel
        if not path.exists():
            print('missing:', rel); continue
        stem = fname[:-6]  # strip "_s.gif"
        sources = ['Abalon Studio']
        twin = PRV / f'{stem.lower()}.gif'
        if twin.exists() and md5(twin) == md5(path):
            sources.append('Dispel RPG PRV')
        items.append({
            'id': f'anim-{stem.lower()}', 'category': CAT, 'group': f'{ROOT_GROUP}/{SECTIONS[folder]}',
            'title': stem[:1].upper() + stem[1:], 'sources': sources,
            'image': path.relative_to(ROOT).as_posix(), 'thumb': path.relative_to(ROOT).as_posix(), 'pixelated': True,
        })
    data = json.loads(JSON.read_text(encoding='utf-8'))
    if not any(c['id'] == CAT for c in data['categories']):
        data['categories'].append(CATEGORY)
    # only this script's folder: other "website" folders (e.g. T-TIME) are kept
    data['items'] = [i for i in data['items'] if not (i['category'] == CAT and i['group'].split('/')[0] == ROOT_GROUP)] + items
    data.setdefault('descriptions', {})[f'{CAT}:{ROOT_GROUP}'] = DESC
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    both = sum(1 for i in items if len(i['sources']) > 1)
    print(f'{len(items)} GIFs ({both} also on the PRV fan site, byte-identical)')
    for sec in SECTIONS.values():
        print(' ', sec, [i['title'] for i in items if i['group'].endswith('/' + sec)])

main()
