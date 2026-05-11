with open('index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

start_idx = -1
end_idx = -1

for i, line in enumerate(lines):
    if '<!-- Hero Section -->' in line:
        start_idx = i
    if '<!-- Footer Section -->' in line:
        end_idx = i

if start_idx != -1 and end_idx != -1:
    content = """        <!-- 404 Section -->
        <section class="page-404-section" style="min-height: 80vh; display: flex; flex-direction: column; align-items: center; justify-content: center; position: relative; background-color: #f4f4f0;">
            <div style="text-align: center; z-index: 2;">
                <h1 style="font-family: 'Anton', sans-serif; font-size: clamp(8rem, 20vw, 20rem); color: #0b0b0b; margin: 0; line-height: 0.8; letter-spacing: -2px;">404</h1>
                <p style="font-family: var(--font-corporate); font-size: clamp(1rem, 2vw, 1.5rem); color: #666; font-weight: 700; text-transform: uppercase; margin: 2rem 0 3rem 0; letter-spacing: 2px;">LOST IN SPACE.</p>
                
                <a href="./index.html" class="f-submit-btn" style="text-decoration: none; width: fit-content; margin: 0 auto; padding: 0 3rem;">
                    <span class="f-btn-text">RETURN TO BASE</span>
                    <span class="f-btn-icon">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#ccff00" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
                            <polyline points="9 18 15 12 9 6"></polyline>
                        </svg>
                    </span>
                </a>
            </div>
        </section>\n"""
    
    new_lines = lines[:start_idx] + [content] + lines[end_idx:]
    with open('404.html', 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
    print('Successfully generated 404.html')
else:
    print('Failed to find sections')
