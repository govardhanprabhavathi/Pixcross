import os
import glob

files = glob.glob('*.html')

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace privacy link
    content = content.replace('<a href="#" class="sf-link">PRIVACY POLICY</a>', '<a href="./privacy.html" class="sf-link">PRIVACY POLICY</a>')
    
    # Replace terms link
    content = content.replace('<a href="#" class="sf-link">TERMS OF SERVE</a>', '<a href="./terms.html" class="sf-link">TERMS OF SERVE</a>')

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f'Updated links in {file}')
