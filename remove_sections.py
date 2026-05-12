import re

def remove_tag_block(content, start_tag, end_tag):
    # This is a bit tricky with regex if there are nested tags of the same name.
    # Since we know footer doesn't have nested footers, and section doesn't have nested sections at this level:
    pattern = re.compile(rf'{start_tag}.*?{end_tag}', re.DOTALL)
    new_content, num_subs = pattern.subn('', content)
    return new_content, num_subs > 0

files_to_remove_footer = ['about.html', 'work.html', 'contact.html', '404.html']

for filename in files_to_remove_footer:
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    modified = False
    
    # Remove footer
    new_content, changed = remove_tag_block(content, r'<footer class="footer-section">', r'</footer>')
    if changed:
        content = new_content
        modified = True
        print(f"Removed footer from {filename}")

    # For 404.html, also remove huge text section
    if filename == '404.html':
        new_content, changed = remove_tag_block(content, r'<section class="huge-text-section">', r'</section>')
        if changed:
            content = new_content
            modified = True
            print(f"Removed huge text section from {filename}")

    if modified:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
