import glob
import re

files = glob.glob('*.html')

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # The header looks like: <a href="#" class="logo-text">PIXCROSSAr</a>
    # Or maybe it has PIXCROSS® already in some files.
    # We will use regex to catch all variants of the logo-text anchor tag.
    
    pattern = r'<a[^>]*class="logo-text"[^>]*>.*?</a>'
    replacement = '<a href="./index.html" class="logo-text">PIXCROSS®</a>'
    
    new_content = re.sub(pattern, replacement, content)
    
    if new_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated header link in {file}")
