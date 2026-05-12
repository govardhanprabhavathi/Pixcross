import glob
import re

files = glob.glob('*.html')

overlay_html = """
    <!-- Page Transition Overlay -->
    <div class="page-transition-overlay is-covering" id="pageTransition">
        <div class="transition-panel"></div>
    </div>
"""

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    if 'id="pageTransition"' in content:
        print(f"Skipping {file}, already has transition.")
        continue

    # Find body tag
    pattern = r'(<body[^>]*>)'
    
    # We want to insert the overlay_html right after the body tag
    replacement = r'\1' + overlay_html
    
    new_content = re.sub(pattern, replacement, content, count=1)
    
    if new_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Injected transition HTML into {file}")
