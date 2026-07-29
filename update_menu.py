import os
import glob
import re

base_path = r"c:\Users\Govardhan\Documents\GitHub\myagencyweb"
html_files = glob.glob(os.path.join(base_path, "*.html"))

new_menu_links = '''<div class="fs-menu-links">
                    <a href="./index.html" class="fs-menu-link" data-text="HOME"><span>HOME</span></a>
                    <a href="./about.html" class="fs-menu-link" data-text="ABOUT"><span>ABOUT</span></a>
                    <a href="./work.html" class="fs-menu-link" data-text="WORK"><span>WORK</span></a>
                    <a href="./web-design.html" class="fs-menu-link" data-text="WEB DESIGN"><span>WEB DESIGN</span></a>
                    <a href="./logo-design.html" class="fs-menu-link" data-text="LOGO DESIGN"><span>LOGO DESIGN</span></a>
                    <a href="./ui-ux-design.html" class="fs-menu-link" data-text="UI/UX DESIGN"><span>UI/UX DESIGN</span></a>
                    <a href="./blog.html" class="fs-menu-link" data-text="BLOG"><span>BLOG</span></a>
                    <a href="./contact.html" class="fs-menu-link" data-text="CONTACT"><span>CONTACT</span></a>
                </div>'''

pattern = re.compile(r'<div class="fs-menu-links">.*?</div>', re.DOTALL)

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if '<div class="fs-menu-links">' in content:
        new_content = pattern.sub(new_menu_links, content)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated menu in {os.path.basename(filepath)}")
