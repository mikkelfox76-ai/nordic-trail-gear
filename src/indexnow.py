"""IndexNow: tells Bing (and so ChatGPT search, Yandex, Seznam, Naver) which pages are new or changed.
Run after a push that publishes or changes pages:
    python3 src/indexnow.py                 # every URL in sitemap.xml
    python3 src/indexnow.py URL [URL ...]    # only these
The key file <KEY>.txt is written to the site root by src/site.py and must stay published.
Needs outbound access to api.indexnow.org. Where the shell is blocked, open the printed GET link in a browser instead."""
import sys, os, re, json, urllib.request, urllib.parse
sys.argv[0:1] = []
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = re.search(r'INDEXNOW_KEY = "([0-9a-f]+)"', open(os.path.join(ROOT, "src/site.py")).read()).group(1)
HOST = "nordictrailgear.no"
urls = sys.argv or re.findall(r"<loc>([^<]+)</loc>", open(os.path.join(ROOT, "sitemap.xml")).read())
body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}).encode()
try:
    r = urllib.request.urlopen(urllib.request.Request("https://api.indexnow.org/indexnow", body, {"Content-Type": "application/json; charset=utf-8"}), timeout=30)
    print("IndexNow:", r.status, len(urls), "URL-er sendt")
except Exception as e:
    print("IndexNow feilet:", e)
    print("Alternativ, én side om gangen i nettleser:")
    print(f"https://api.indexnow.org/indexnow?url={urllib.parse.quote(urls[0], safe='')}&key={KEY}")
