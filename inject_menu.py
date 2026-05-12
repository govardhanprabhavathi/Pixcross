import glob
import re

files = glob.glob('*.html')

menu_html = """
    <!-- Full Screen Menu -->
    <div class="fs-menu" id="fsMenu">
        <div class="fs-menu-bg">
            <div class="fs-menu-bg-line"></div>
            <div class="fs-menu-bg-line"></div>
            <div class="fs-menu-bg-line"></div>
            <div class="fs-menu-bg-line"></div>
        </div>

        <div class="fs-menu-content" id="fsMenuContent">
            <!-- Left Card (Desktop only, Col 1) -->
            <div class="fs-menu-left">
                <div class="fs-menu-card-wrapper" style="border: none;">
                    <!-- Main Card completely filled with image -->
                    <div class="fs-menu-card" style="padding: 0; width: 100%; height: 100%;">
                        <img src="./assets/menu_pic.png" class="fs-menu-card-img" alt="Featured Work" style="height: 100%; width: 100%; opacity: 1; border-radius: 8px;" onerror="this.src='https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?q=80&w=1000&auto=format&fit=crop';">
                    </div>
                </div>
            </div>

            <!-- Empty Col 2 -->
            <div class="fs-menu-col-2"></div>

            <!-- Right Links (Col 3-4) -->
            <div class="fs-menu-right">
                <div class="fs-menu-links">
                    <a href="./index.html" class="fs-menu-link" data-text="HOME"><span>HOME</span></a>
                    <a href="./about.html" class="fs-menu-link" data-text="ABOUT"><span>ABOUT</span></a>
                    <a href="./work.html" class="fs-menu-link" data-text="WORK"><span>WORK</span></a>
                    <a href="./contact.html" class="fs-menu-link" data-text="CONTACT"><span>CONTACT</span></a>
                    <a href="./404.html" class="fs-menu-link" data-text="404"><span>404</span></a>
                </div>

                <div class="fs-menu-contact">
                    <div class="fs-menu-phone">+91 9380519172</div>
                    <a href="mailto:SALES@PIXCROSS.COM" class="fs-menu-email">SALES@PIXCROSS.COM</a>
                </div>

                <div class="fs-menu-socials">
                    <div class="fs-menu-socials-title">[SOCIALS]</div>
                    <a href="#" class="fs-menu-social-link"><span>1.0</span> X / TWITTER</a>
                    <a href="#" class="fs-menu-social-link"><span>1.2</span> INSTAGRAM</a>
                    <a href="#" class="fs-menu-social-link"><span>1.1</span> LINKEDIN</a>
                    <a href="#" class="fs-menu-social-link"><span>1.3</span> YOUTUBE</a>
                </div>
            </div>
        </div>
    </div>

    <!-- 4-Column Wipe Transition -->
    <div class="menu-wipe-container" id="menuWipeContainer">
        <div class="menu-wipe-panel"></div>
        <div class="menu-wipe-panel"></div>
        <div class="menu-wipe-panel"></div>
        <div class="menu-wipe-panel"></div>
    </div>
"""

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove existing menu
    content = re.sub(r'<!-- Full Screen Menu -->.*?<div class="menu-wipe-panel"></div>\s*</div>\s*', '', content, flags=re.DOTALL)

    # Insert just before </body>
    new_content = content.replace('</body>', f"{menu_html}\n</body>")
    
    if new_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Injected updated menu HTML into {file}")

