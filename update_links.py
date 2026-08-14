import os
import re

directory = r"C:\Users\Govardhan\Documents\GitHub\myagencyweb"

url_map = {
    'ui-ux-design.html': '/uiux',
    'web-design.html': '/webdesign',
    'logo-design.html': '/logos',
    'uiux.html': '/uiux',
    'webdesign.html': '/webdesign',
    'logos.html': '/logos',
    'index.html': '/',
    'about.html': '/about',
    'contact.html': '/contact',
    'ask.html': '/ask',
    'blog.html': '/blog',
    'privacy.html': '/privacy',
    'terms.html': '/terms',
    'work.html': '/work'
}

def update_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content
    
    # We want to replace href="./filename.html", href="filename.html", href="/filename.html" 
    # to the new clean URL.
    
    for old_name, new_url in url_map.items():
        # Match href="./old_name" or href="old_name" or href="/old_name"
        pattern = r'href=["\'](?:\./|/)?' + re.escape(old_name) + r'["\']'
        content = re.sub(pattern, f'href="{new_url}"', content)
        
        # Also handle JavaScript window.location.href updates if any
        pattern_js = r'window\.location\.href\s*=\s*["\'](?:\./|/)?' + re.escape(old_name) + r'["\']'
        content = re.sub(pattern_js, f'window.location.href="{new_url}"', content)

    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filepath}")

for root, dirs, files in os.walk(directory):
    for file in files:
        if file.endswith('.html') or file.endswith('.js'):
            update_file(os.path.join(root, file))

print("Link update complete.")
