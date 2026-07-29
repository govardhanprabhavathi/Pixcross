import os
import glob

base_path = r"c:\Users\Govardhan\Documents\GitHub\myagencyweb"
html_files = glob.glob(os.path.join(base_path, "*.html"))

target = '<a href="./terms.html" class="sf-link">TERMS OF SERVE</a>'
replacement = '''<a href="./terms.html" class="sf-link">TERMS OF SERVE</a>
                            <span style="color: #666; margin: 0 10px;">|</span>
                            <a rel="ai-search" href="/llms.txt" class="sf-link">AI</a>'''

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    if target in content and 'rel="ai-search"' not in content:
        content = content.replace(target, replacement)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Added GEO link to {os.path.basename(filepath)}")
