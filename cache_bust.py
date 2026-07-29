import os
import re

index_path = r"c:\Users\Govardhan\Documents\GitHub\myagencyweb\index.html"

with open(index_path, 'r', encoding='utf-8') as f:
    html = f.read()

# Replace .mp4 or .mp4?v=1 with .mp4?v=2
new_html = re.sub(r'\.mp4(\?v=\d+)?', '.mp4?v=2', html)

with open(index_path, 'w', encoding='utf-8') as f:
    f.write(new_html)

print("Added cache buster to video files.")
