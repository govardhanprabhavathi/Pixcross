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
    content = """        <!-- Contact Hero Section -->
        <section class="page-hero-section" style="min-height: 40vh; display: flex; flex-direction: column; justify-content: flex-end; padding-bottom: 5vh;">
            <div class="h-r2-c1">
                <div class="rolling-text-container" style="padding-top: 10vh;">
                    <div class="rolling-text-track">
                        <span class="rolling-text">LET'S TALK</span>
                        <span class="rolling-text-separator">*</span>
                        <span class="rolling-text">LET'S TALK</span>
                        <span class="rolling-text-separator">*</span>
                        <span class="rolling-text">LET'S TALK</span>
                        <span class="rolling-text-separator">*</span>
                        <span class="rolling-text">LET'S TALK</span>
                        <span class="rolling-text-separator">*</span>
                    </div>
                </div>
            </div>
        </section>

        <!-- Contact Form Section -->
        <section class="contact-form-section" style="background-color: #0b0b0b; padding: 10vh 2.5vw; position: relative; z-index: 2; color: #fff;">
            <div class="grid-overlay" style="border-color: rgba(255,255,255,0.1);">
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
                <div class="grid-line" style="background-color: rgba(255,255,255,0.1);"></div>
            </div>

            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 5vw; position: relative; z-index: 2;">
                <!-- Left Column: Info -->
                <div style="display: flex; flex-direction: column; gap: 4rem;">
                    <div>
                        <h2 style="font-family: 'Anton', sans-serif; font-size: clamp(3rem, 5vw, 5rem); margin: 0; line-height: 1;">NEW BUSINESS</h2>
                        <a href="mailto:SALES@PIXCROSS.COM" style="font-family: var(--font-corporate); font-size: 1.5rem; color: #ccff00; text-decoration: none; font-weight: 700; margin-top: 1rem; display: block;">SALES@PIXCROSS.COM</a>
                    </div>
                    <div>
                        <h3 style="font-family: 'Anton', sans-serif; font-size: 2rem; margin: 0 0 1rem 0; color: #888;">HEADQUARTERS</h3>
                        <p style="font-family: var(--font-corporate); color: #fff; font-size: 1.2rem; line-height: 1.5; margin: 0;">
                            Nagasandra<br>
                            Bangalore, Karnataka 560073<br>
                            +91 9380519172
                        </p>
                    </div>
                </div>

                <!-- Right Column: Form -->
                <div>
                    <form style="display: flex; flex-direction: column; gap: 2rem;">
                        <div style="display: flex; flex-direction: column; gap: 0.5rem;">
                            <label style="font-family: var(--font-corporate); font-size: 0.8rem; font-weight: 700; color: #888; text-transform: uppercase;">Your Name</label>
                            <input type="text" placeholder="John Doe" style="background: none; border: none; border-bottom: 1px solid rgba(255,255,255,0.2); color: #fff; font-family: var(--font-corporate); font-size: 1.2rem; padding: 0.5rem 0; outline: none; transition: border-color 0.3s ease;">
                        </div>
                        <div style="display: flex; flex-direction: column; gap: 0.5rem;">
                            <label style="font-family: var(--font-corporate); font-size: 0.8rem; font-weight: 700; color: #888; text-transform: uppercase;">Your Email</label>
                            <input type="email" placeholder="john@example.com" style="background: none; border: none; border-bottom: 1px solid rgba(255,255,255,0.2); color: #fff; font-family: var(--font-corporate); font-size: 1.2rem; padding: 0.5rem 0; outline: none; transition: border-color 0.3s ease;">
                        </div>
                        <div style="display: flex; flex-direction: column; gap: 0.5rem;">
                            <label style="font-family: var(--font-corporate); font-size: 0.8rem; font-weight: 700; color: #888; text-transform: uppercase;">Project Details</label>
                            <textarea placeholder="Tell us about your project..." rows="4" style="background: none; border: none; border-bottom: 1px solid rgba(255,255,255,0.2); color: #fff; font-family: var(--font-corporate); font-size: 1.2rem; padding: 0.5rem 0; outline: none; transition: border-color 0.3s ease; resize: none;"></textarea>
                        </div>
                        <button type="submit" class="f-submit-btn" style="margin-top: 2rem; height: 4.5rem; width: 100%; max-width: 300px;">
                            <span class="f-btn-text">SEND MESSAGE</span>
                            <span class="f-btn-icon">
                                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#ccff00" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
                                    <polyline points="9 18 15 12 9 6"></polyline>
                                </svg>
                            </span>
                        </button>
                    </form>
                </div>
            </div>
        </section>\n"""
    
    new_lines = lines[:start_idx] + [content] + lines[end_idx:]
    with open('contact.html', 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
    print('Successfully generated contact.html')
else:
    print('Failed to find sections')
