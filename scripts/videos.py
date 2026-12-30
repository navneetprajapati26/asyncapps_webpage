"""Refresh the static channel snapshot before Astro builds."""
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

feed = "https://www.youtube.com/feeds/videos.xml?channel_id=UC-rgOwkrO-x8lUt8l0VldEQ"
snapshot = Path("src/data/videos.json")
ns = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015", "m": "http://search.yahoo.com/mrss/"}
try:
    if len(sys.argv) > 1:
        root = ET.parse(sys.argv[1]).getroot()
    else:
        with urllib.request.urlopen(feed, timeout=15) as response:
            root = ET.parse(response).getroot()
    videos = []
    for entry in root.findall("a:entry", ns):
        videos.append(dict(id=entry.findtext("yt:videoId", namespaces=ns),
                           title=entry.findtext("a:title", namespaces=ns),
                           thumbnail=entry.find("m:group/m:thumbnail", ns).attrib["url"]))
    if not videos:
        raise ValueError("Empty video feed")
    snapshot.write_text(json.dumps(videos, ensure_ascii=False, indent=2) + "\n")
except (OSError, ET.ParseError, ValueError) as error:
    if not snapshot.exists():
        raise
    print(f"Using saved channel snapshot ({error})")
