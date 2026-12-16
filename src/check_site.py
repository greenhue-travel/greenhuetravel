"""그린휴 홈페이지 점검표 — 올리기 전과 매주 한 번 실행.
python3 src/check_site.py [기준일 YYYY-MM-DD]
1) 구조화 데이터(JSON-LD) 문법 오류
2) 지난 행사·마감일(startDate/endDate/validThrough)
3) 화면 카드 마감일(data-until) 지난 것 (자동 숨김이지만 정리 대상)
4) 회사 수치 불일치(연수·누적 인원·대회 횟수)
5) 사이트맵에 있으나 noindex 인 페이지, canonical 누락 페이지
"""
import re, json, sys, glob, datetime, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
today = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
files = sorted(glob.glob('*.html')) + ['llms.txt'] + sorted(glob.glob('src/*.html'))
probs = []
info = []
STD = {'연수': '4년', '인원': '2,000', '대회': '11회'}
for f in files:
    s = open(f, encoding='utf-8').read()
    noindex = 'noindex' in s
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            d = json.loads(m)
        except Exception as e:
            probs.append((f, 'JSON-LD 문법 오류', str(e)[:80])); continue
        txt = json.dumps(d, ensure_ascii=False)
        for k in ('startDate', 'endDate', 'validThrough'):
            for v in re.findall(rf'"{k}": "([0-9-]+)', txt):
                if v[:10] < today and not noindex:
                    probs.append((f, f'지난 날짜 {k}', f"{v} · {d.get('name','')}"))
    for v in re.findall(r'data-until="([0-9-]+)"', s):
        if v < today:
            info.append((f, '마감 지난 화면 카드(자동 숨김, 정리 대상)', v))
    if not noindex and f.endswith('.html') and not f.startswith('src/') and not f.startswith('google'):
        if 'rel="canonical"' not in s:
            probs.append((f, 'canonical 누락', ''))
    for m in re.finditer(r'([0-9]+)년(간| 동안| 간)', s):
        if m.group(1) in ('3',) :
            probs.append((f, '연수 확인(기준 4년)', s[max(0,m.start()-20):m.end()+10].replace('\n',' ')))
    for m in re.finditer(r'(골프대회|대회)[^<\n]{0,8}?([0-9]+)회', s):
        if m.group(2) != '11':
            probs.append((f, '대회 횟수 확인(기준 11회)', m.group(0)))
sm = open('sitemap.xml', encoding='utf-8').read()
for loc in re.findall(r'<loc>https://greenhuetravel.com/([^<]*)</loc>', sm):
    p = (loc or 'index') + '.html'
    if os.path.exists(p) and 'noindex' in open(p, encoding='utf-8').read():
        probs.append(('sitemap.xml', '비공개(noindex) 페이지가 사이트맵에 있음', p))
print(f'기준일 {today} · 점검 파일 {len(files)}개 · 지적 {len(probs)}건')
for p in probs: print(' -', ' | '.join(p))
if info:
    print(f'참고 {len(info)}건 (손님 화면에는 안 보임)')
    for p in info: print('   ·', ' | '.join(p))
