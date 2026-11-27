
from pathlib import Path
from html import escape
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "_site"
BASE_URL = "https://yaoji678.github.io/687999/"
LIMIT = 5000

SITE.mkdir(exist_ok=True)

files = sorted(
    p for p in ROOT.rglob("*.txt")
    if ".git" not in p.parts and "_site" not in p.parts
)[:LIMIT]

links = []
urls = []

for file in files:
    title = file.stem
    content = file.read_text(encoding="utf-8-sig", errors="replace")

    # 实际磁盘路径保留中文原名
    relative = file.relative_to(ROOT).with_suffix("").as_posix()
    disk_page = f"articles/{relative}.html"

    # 网页链接单独进行 URL 编码
    url_page = "articles/" + quote(relative, safe="/") + ".html"

    target = SITE / disk_page
    target.parent.mkdir(parents=True, exist_ok=True)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(content[:120], quote=True)}">
<link rel="canonical" href="{BASE_URL}{url_page}">
</head>
<body>
<h1>{escape(title)}</h1>
<p>{escape(content)}</p>
</body>
</html>"""

    target.write_text(html, encoding="utf-8")

    links.append(
        f'<li><a href="{url_page}">{escape(title)}</a></li>'
    )
    urls.append(
        f"<url><loc>{escape(BASE_URL + url_page)}</loc></url>"
    )

index = """<!DOCTYPE html>
<html lang="zh-CN">
<head><meta charset="UTF-8"><title>文章目录</title></head>
<body>
<h1>文章目录</h1>
<ul>""" + "".join(links) + """</ul>
</body>
</html>"""

(SITE / "index.html").write_text(index, encoding="utf-8")

sitemap = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">""" \
+ "".join(urls) + "</urlset>"

(SITE / "sitemap.xml").write_text(sitemap, encoding="utf-8")

print(f"测试完成：成功生成 {len(files)} 篇文章")
