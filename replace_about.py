with open('about.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

start_idx = -1
end_idx = -1

for i, line in enumerate(lines):
    if '<!-- Hero Section -->' in line:
        start_idx = i
    if '<!-- Footer Section -->' in line:
        end_idx = i

if start_idx != -1 and end_idx != -1:
    content = """        <!-- About Hero Section -->
        <section class="page-hero-section">
            <div class="h-r2-c1">
                <div class="rolling-text-container" style="padding-top: 15vh;">
                    <div class="rolling-text-track">
                        <span class="rolling-text">WHO WE ARE</span>
                        <span class="rolling-text-separator">*</span>
                        <span class="rolling-text">WHO WE ARE</span>
                        <span class="rolling-text-separator">*</span>
                        <span class="rolling-text">WHO WE ARE</span>
                        <span class="rolling-text-separator">*</span>
                        <span class="rolling-text">WHO WE ARE</span>
                        <span class="rolling-text-separator">*</span>
                    </div>
                </div>
            </div>
        </section>

        <!-- About Philosophy Section -->
        <section class="about-philosophy-section" style="position:relative; z-index: 2;">
            <div class="grid-overlay">
                <div class="grid-line"></div><div class="grid-line"></div><div class="grid-line"></div><div class="grid-line"></div><div class="grid-line"></div>
            </div>
            
            <div style="grid-column: 1 / 5; margin-top: 10vh; margin-left: 2.5vw;">
                <h1 style="font-family: 'Anton', sans-serif; font-size: clamp(3rem, 6vw, 6rem); color: #0b0b0b; text-transform: uppercase; line-height: 1;">DRIVEN BY DESIGN. <br>POWERED BY CODE.</h1>
            </div>

            <div style="grid-column: 2 / 5; margin-top: 5vh; margin-bottom: 10vh; padding-right: 2.5vw; z-index: 2;">
                <p style="font-family: var(--font-corporate); font-size: clamp(1rem, 2vw, 1.5rem); color: #666; font-weight: 500; line-height: 1.6; max-width: 800px;">
                    At Pixcross, we believe the digital space is a canvas for innovation. We don't just build websites; we craft immersive, high-performance interactive experiences that push the boundaries of what is possible on the modern web. Every pixel is intentional, every animation is deliberate, and every line of code is optimized for excellence.
                </p>
            </div>
        </section>

        <!-- Team Section -->
        <section class="about-team-section" style="background-color: #0b0b0b; color: #f4f4f0; padding: 10vh 0; position: relative; z-index: 2;">
            <div class="grid-overlay" style="border-color: rgba(255,255,255,0.1);">
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
            </div>

            <div style="grid-column: 1 / 5; margin-left: 2.5vw; margin-bottom: 5vh; z-index: 2;">
                <h2 style="font-family: 'Anton', sans-serif; font-size: clamp(2rem, 4vw, 4rem); color: #ccff00; margin: 0;">CORE TEAM</h2>
            </div>

            <div style="grid-column: 1 / 5; display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 2.5vw; padding: 0 2.5vw; z-index: 2; position: relative;">
                <!-- Team Member 1 -->
                <div style="border: 1px solid rgba(255,255,255,0.2); padding: 2rem; position: relative; overflow: hidden; display: flex; flex-direction: column; align-items: center; text-align: center;">
                    <img src="./assets/profile.jpeg" style="width: 100%; aspect-ratio: 1; object-fit: cover; filter: grayscale(100%); margin-bottom: 1rem;" alt="Govardhan Yasani">
                    <h3 style="font-family: 'Anton', sans-serif; font-size: 1.5rem; margin: 0; color: #fff;">GOVARDHAN YASANI</h3>
                    <p style="font-family: var(--font-corporate); color: #ccff00; font-weight: 700; font-size: 0.8rem; margin-top: 0.5rem;">FOUNDER & LEAD ENGINEER</p>
                </div>
            </div>
        </section>\n"""
    
    new_lines = lines[:start_idx] + [content] + lines[end_idx:]
    with open('about.html', 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
    print('Successfully modified about.html')
else:
    print('Failed to find sections')
