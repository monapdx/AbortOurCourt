from pathlib import Path
import re, json, html
from datetime import date
from email.utils import formatdate
import xml.etree.ElementTree as ET
base = "https://abortsupremecourt.com"
title = "Abort the Supreme Court | Blog"
items = []
for p in sorted(Path("blog/posts").glob("*.html")):
    s = p.read_text(encoding="utf-8")
    def get(pattern):
        return re.search(pattern, s, re.S).group(1)
    url = base + "/" + p.as_posix()
    items.append(dict(id=url,url=url,title=html.unescape(re.sub(r"<[^>]+>","",get(r"<h1[^>]*>(.*?)</h1>"))),summary=html.unescape(get(r'<meta name="description" content="([^"]+)"')),content_html=get(r'<div class="e-content">(.*?)</div>').strip(),date_published=get(r'<time[^>]*datetime="([^"]+)"')+"T00:00:00Z",authors=[dict(name="Ashly Lorenzana")]))
items.sort(key=lambda i:i["date_published"],reverse=True)
Path("feed.json").write_text(json.dumps(dict(version="https://jsonfeed.org/version/1.1",title=title,home_page_url=base+"/posts.html",feed_url=base+"/feed.json",items=items),ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
ET.register_namespace("atom","http://www.w3.org/2005/Atom")
rss=ET.Element("rss",version="2.0")
c=ET.SubElement(rss,"channel")
def add(parent,key,value): ET.SubElement(parent,key).text=value
add(c,"title",title)
add(c,"link",base+"/posts.html")
add(c,"description","Essays on abortion autonomy, storytelling, and reproductive justice.")
ET.SubElement(c,"{http://www.w3.org/2005/Atom}link",href=base+"/feed.xml",rel="self",type="application/rss+xml")
from datetime import datetime
for i in items:
    n=ET.SubElement(c,"item")
    for k,v in [("title",i["title"]),("link",i["url"]),("guid",i["id"]),("description",i["summary"]),("pubDate",formatdate(datetime.fromisoformat(i["date_published"]).timestamp(),usegmt=True))]: add(n,k,v)
ET.indent(rss)
ET.ElementTree(rss).write("feed.xml",encoding="utf-8",xml_declaration=True)
