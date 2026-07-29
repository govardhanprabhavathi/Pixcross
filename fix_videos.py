import os
import re

index_path = r"c:\Users\Govardhan\Documents\GitHub\myagencyweb\index.html"

with open(index_path, 'r', encoding='utf-8') as f:
    html = f.read()

# Pattern to find <video> tags wrapping a <source>
# We will match: <video autoplay loop muted playsinline>\s*<source src="(.*?)" type="video/mp4">\s*</video>
pattern = re.compile(r'<video\s+autoplay\s+loop\s+muted\s+playsinline>\s*<source\s+src="([^"]+)"\s+type="video/mp4">\s*</video>', re.DOTALL)

def replacer(match):
    src = match.group(1)
    return f'<video src="{src}" autoplay loop muted playsinline></video>'

new_html = pattern.sub(replacer, html)

# Just in case they had other attributes
pattern2 = re.compile(r'<video([^>]*)>\s*<source\s+src="([^"]+)"\s+type="video/mp4">\s*</video>', re.DOTALL)
def replacer2(match):
    attrs = match.group(1)
    src = match.group(2)
    return f'<video{attrs} src="{src}"></video>'

new_html = pattern2.sub(replacer2, new_html)

with open(index_path, 'w', encoding='utf-8') as f:
    f.write(new_html)

print("Updated video tags.")
