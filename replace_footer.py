import os
import re

files = ['about.html', 'work.html', 'contact.html', '404.html']

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # The goal is to replace the bottom row content
    pattern = r'<!-- Bottom Row -->.*?</div>\s*</div>\s*</section>'
    
    new_bottom = """<!-- Bottom Row -->
                    <div class="sf-row-bottom">
                        <div class="sf-col-left">
                            <a href="#" class="sf-link">PRIVACY POLICY</a>
                        </div>
                        <div class="sf-col-center">
                            <div class="sf-framer">
                                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                                    stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                    <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon>
                                </svg>
                                BUILT BY PIXCROSS
                            </div>
                        </div>
                        <div class="sf-col-right">
                            <a href="#" class="sf-link">TERMS OF SERVE</a>
                        </div>
                    </div>
                </div>
            </section>"""

    new_content = re.sub(pattern, new_bottom, content, flags=re.DOTALL)
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f'Updated {file}')
