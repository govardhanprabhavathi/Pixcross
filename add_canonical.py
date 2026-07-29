import os
import re

html_files = [
    "index.html", "about.html", "work.html", "contact.html", 
    "404.html", "ask.html", "privacy.html", "terms.html"
]

for filename in html_files:
    filepath = os.path.join(r"c:\Users\Govardhan\Documents\GitHub\myagencyweb", filename)
    if not os.path.exists(filepath):
        continue
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Generate canonical URL
    if filename == "index.html":
        canonical_url = "https://pixcross.com/"
    else:
        canonical_url = f"https://pixcross.com/{filename}"
        
    canonical_tag = f'    <link rel="canonical" href="{canonical_url}" />\n'
    
    # Check if already has canonical
    if '<link rel="canonical"' in content:
        print(f"Canonical already exists in {filename}")
        continue
        
    # Inject canonical tag before Google Fonts or just before </head>
    if '<!-- Google Fonts -->' in content:
        content = content.replace('<!-- Google Fonts -->', canonical_tag + '    <!-- Google Fonts -->')
    else:
        content = content.replace('</head>', canonical_tag + '</head>')
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print(f"Added canonical tag to {filename}")
