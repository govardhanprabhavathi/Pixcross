import os
import re

index_path = r"c:\Users\Govardhan\Documents\GitHub\myagencyweb\index.html"

with open(index_path, 'r', encoding='utf-8') as f:
    html = f.read()

# Replace lgVideo
html = re.sub(
    r'<video id="lgVideo"[^>]*></video>',
    '<video id="lgVideo" class="bg-video lg-video" autoplay loop muted playsinline preload="auto">\n                        <source src="/assets/lg_xl_hero_bg.mp4?v=4" type="video/mp4">\n                    </video>',
    html
)

# Replace smVideo
html = re.sub(
    r'<video id="smVideo"[^>]*></video>',
    '<video id="smVideo" class="bg-video sm-video" autoplay loop muted playsinline preload="auto">\n                        <source src="/assets/sm_md_hero_bg.mp4?v=4" type="video/mp4">\n                    </video>',
    html
)

with open(index_path, 'w', encoding='utf-8') as f:
    f.write(html)

print("Fixed hero videos to use absolute paths and <source> tags.")
