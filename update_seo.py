import os
import glob

def update_seo_tags():
    html_files = glob.glob("*.html")
    
    for file in html_files:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # Target string to replace
        target = '<meta property="og:image" content="https://pixcross.com/assets/og-image.png">'
        
        if target in content:
            # First, check if twitter card is already added to avoid duplicates
            if 'name="twitter:card"' not in content:
                replacement = '''<meta property="og:image" content="https://pixcross.com/assets/og-image.jpg">
    <!-- Twitter Card data -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="Pixcross — Creative Web Design Agency">
    <meta name="twitter:description" content="Pixcross creates modern websites, branding, and digital experiences for growing brands.">
    <meta name="twitter:image" content="https://pixcross.com/assets/og-image.jpg">'''
                new_content = content.replace(target, replacement)
            else:
                new_content = content.replace(target, '<meta property="og:image" content="https://pixcross.com/assets/og-image.jpg">')
                
            if new_content != content:
                with open(file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Updated {file}")
        else:
            print(f"Target string not found in {file}")

if __name__ == "__main__":
    update_seo_tags()
