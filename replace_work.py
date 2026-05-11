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
    content = """        <!-- Work Hero Section -->
        <section class="page-hero-section" style="min-height: 50vh; display: flex; flex-direction: column; justify-content: flex-end; padding-bottom: 5vh;">
            <div class="h-r2-c1">
                <div class="rolling-text-container" style="padding-top: 10vh;">
                    <div class="rolling-text-track">
                        <span class="rolling-text">SELECTED ARCHIVE</span>
                        <span class="rolling-text-separator">*</span>
                        <span class="rolling-text">SELECTED ARCHIVE</span>
                        <span class="rolling-text-separator">*</span>
                        <span class="rolling-text">SELECTED ARCHIVE</span>
                        <span class="rolling-text-separator">*</span>
                    </div>
                </div>
            </div>
        </section>

        <!-- Work Grid Section -->
        <section class="work-grid-section" style="background-color: #0b0b0b; padding: 10vh 2.5vw; position: relative; z-index: 2;">
            <div class="grid-overlay" style="border-color: rgba(255,255,255,0.1);">
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
            </div>

            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(400px, 1fr)); gap: 5vw; position: relative; z-index: 2;">
                <!-- Project 1 -->
                <div class="work-card" style="display: flex; flex-direction: column; gap: 1rem;">
                    <div style="width: 100%; aspect-ratio: 16/9; background-color: #1e1e1e; overflow: hidden; position: relative;">
                        <!-- Placeholder for project video/image -->
                        <div style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; color: rgba(255,255,255,0.2); font-family: 'Anton', sans-serif; font-size: 2rem;">PROJECT ASSET</div>
                    </div>
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <h3 style="font-family: 'Anton', sans-serif; font-size: 2rem; color: #fff; margin: 0; text-transform: uppercase;">AURA HEALTH</h3>
                        <span style="font-family: var(--font-corporate); color: #ccff00; font-weight: 700; font-size: 0.8rem; border: 1px solid #ccff00; padding: 0.25rem 0.5rem; border-radius: 20px;">UI/UX DESIGN</span>
                    </div>
                </div>

                <!-- Project 2 -->
                <div class="work-card" style="display: flex; flex-direction: column; gap: 1rem;">
                    <div style="width: 100%; aspect-ratio: 16/9; background-color: #1e1e1e; overflow: hidden; position: relative;">
                        <div style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; color: rgba(255,255,255,0.2); font-family: 'Anton', sans-serif; font-size: 2rem;">PROJECT ASSET</div>
                    </div>
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <h3 style="font-family: 'Anton', sans-serif; font-size: 2rem; color: #fff; margin: 0; text-transform: uppercase;">SYNTH VITAL</h3>
                        <span style="font-family: var(--font-corporate); color: #ccff00; font-weight: 700; font-size: 0.8rem; border: 1px solid #ccff00; padding: 0.25rem 0.5rem; border-radius: 20px;">APP DEVELOPMENT</span>
                    </div>
                </div>
            </div>
        </section>\n"""
    
    new_lines = lines[:start_idx] + [content] + lines[end_idx:]
    with open('work.html', 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
    print('Successfully generated work.html')
else:
    print('Failed to find sections')
