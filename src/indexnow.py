"""바뀐 공개 페이지 주소를 IndexNow(빙·네이버 등)에 알린다.
사용: indexnow.py <키> [바뀐 파일 ...]   파일이 없으면 사이트맵 전체.  --dry 는 보내지 않고 보여 주기만."""
import json, re, sys, time, urllib.request, urllib.error
HOST = "greenhuetravel.com"
UA = {"User-Agent": "Mozilla/5.0 (compatible; greenhue-indexnow)"}

def targets(files, sitemap):
    urls = re.findall(r"<loc>(.*?)</loc>", sitemap)
    if not files:
        return urls
    want = {f"https://{HOST}/" + ("" if f == "index.html" else f[:-5])
            for f in files if f.endswith(".html")}
    return [u for u in urls if u in want]  # 사이트맵에 있는 공개 페이지만

def main(argv):
    dry = "--dry" in argv
    argv = [a for a in argv if a != "--dry"]
    key, files = argv[0], argv[1:]
    urls = targets(files, open("sitemap.xml", encoding="utf-8").read())
    print("\n".join(urls) or "알릴 공개 페이지 없음")
    if dry or not urls:
        return 0
    loc = f"https://{HOST}/{key}.txt"
    for _ in range(20):  # 배포가 끝나 키 파일이 열릴 때까지 최대 10분
        try:
            if urllib.request.urlopen(urllib.request.Request(loc, headers=UA), timeout=20).read().decode().strip() == key:
                break
        except (urllib.error.URLError, TimeoutError) as e:
            print("대기:", e)
        time.sleep(30)
    else:
        print("키 파일이 열리지 않아 보내지 못함"); return 1
    time.sleep(90)  # 키가 이미 있던 경우에도 새 페이지 배포를 기다림
    body = json.dumps({"host": HOST, "key": key, "keyLocation": loc, "urlList": urls}).encode()
    bad = 0
    for ep in ("https://api.indexnow.org/indexnow", "https://searchadvisor.naver.com/indexnow"):
        try:
            r = urllib.request.urlopen(urllib.request.Request(ep, body, {**UA, "Content-Type": "application/json; charset=utf-8"}), timeout=30)
            print(ep, r.status)
        except (urllib.error.URLError, TimeoutError) as e:
            bad = 1; print(ep, "실패", e)
    return bad

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
