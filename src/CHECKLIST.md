# 상품·행사가 바뀔 때 함께 바꿀 곳 (그린휴)

상품 추가·마감·가격·일정 변경, 회사 수치(연수·누적 인원·대회 횟수) 변경 시 아래를 한 번에 모두 바꾼다.

1. 홈페이지 화면: index.html 행사 카드(data-until 마감일 포함), 해당 상품 페이지
2. 홈페이지 숨은 정보: index.html · src/deploy_head.html 의 구조화 데이터(Event·TouristTrip)
3. AI 안내 파일: llms.txt
4. 사이트맵: sitemap.xml (새 페이지 추가, 비공개 페이지 제외, lastmod)
5. 인스타그램 소개·고정 게시물
6. 네이버 스마트플레이스 상세설명, 구글 비즈니스 프로필 설명
7. 카카오톡 채널 소개·소식

올리기 전 반드시: python3 src/check_site.py  → 지적 0건 확인 후 push

회사 수치 기준(2026-12-16): 4년 · 2,000명 이상 · 회원 골프대회 11회 · 대표전화 0503-7155-0662 · contact@greenhuetravel.com · 주소 관악로 168 4층
