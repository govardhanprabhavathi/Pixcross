import os
import re

base_path = r"c:\Users\Govardhan\Documents\GitHub\myagencyweb"
about_path = os.path.join(base_path, "about.html")

with open(about_path, 'r', encoding='utf-8') as f:
    about_html = f.read()

# Helper to generate a new page based on about.html
def generate_page(filename, title, meta_desc, content_html, heading=""):
    html = about_html
    # Replace title
    html = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', html)
    # Replace meta description
    html = re.sub(r'<meta name="description" content=".*?"', f'<meta name="description" content="{meta_desc}"', html)
    html = re.sub(r'<meta property="og:title" content=".*?"', f'<meta property="og:title" content="{title}"', html)
    html = re.sub(r'<meta property="og:description" content=".*?"', f'<meta property="og:description" content="{meta_desc}"', html)
    html = re.sub(r'<meta name="twitter:title" content=".*?"', f'<meta name="twitter:title" content="{title}"', html)
    html = re.sub(r'<meta name="twitter:description" content=".*?"', f'<meta name="twitter:description" content="{meta_desc}"', html)
    html = re.sub(r'<meta property="og:url" content=".*?"', f'<meta property="og:url" content="https://pixcross.com/{filename}"', html)
    html = re.sub(r'<link rel="canonical" href=".*?" />', f'<link rel="canonical" href="https://pixcross.com/{filename}" />', html)

    # Extract header up to the opening of minimal-contact-section
    match = re.search(r'(<!-- New Minimal About Section -->.*?</section>)', html, re.DOTALL)
    if match:
        old_section = match.group(1)
        
        # Build new section keeping the same style
        new_section = f'''
            <!-- Service SEO Section -->
            <section class="minimal-contact-section" style="position: relative; z-index: 2; padding-top: 10vh; padding-bottom: 5vh; color: #0b0b0b; min-height: 50vh; display: flex; flex-direction: column; justify-content: center; background-color: transparent;">
                <div style="padding: 0 2.5vw; margin-bottom: 2rem;">
                    <h1 style="font-family: 'Montserrat', sans-serif; font-weight: 900; font-size: clamp(2.5rem, 9vw, 6rem); color: #1e1e1e; line-height: 0.9; letter-spacing: -2px; margin: 0; text-transform: uppercase;">
                        {heading}
                    </h1>
                </div>
                <div style="background-color: #ccff00; width: 100vw; margin-left: calc(-50vw + 50%); padding: clamp(0.5rem, 2vw, 1.5rem) 0; overflow: hidden; display: flex; align-items: center; margin-bottom: 2rem; margin-top: 1rem;">
                    <div class="rolling-text-track" style="animation: rollTextLeft 25s linear infinite; display: inline-flex; white-space: nowrap; align-items: center;">
                        <span style="font-family: 'Montserrat', sans-serif; font-weight: 900; font-size: clamp(1.8rem, 5vw, 6rem); line-height: 1; color: #1e1e1e; text-transform: uppercase; padding-right: 3rem; letter-spacing: -1px;">PIXCROSS • BANGALORE • PIXCROSS • BANGALORE • PIXCROSS • BANGALORE • PIXCROSS • BANGALORE • </span>
                        <span style="font-family: 'Montserrat', sans-serif; font-weight: 900; font-size: clamp(1.8rem, 5vw, 6rem); line-height: 1; color: #1e1e1e; text-transform: uppercase; padding-right: 3rem; letter-spacing: -1px;">PIXCROSS • BANGALORE • PIXCROSS • BANGALORE • PIXCROSS • BANGALORE • PIXCROSS • BANGALORE • </span>
                    </div>
                </div>
                <div class="contact-new-grid" style="display: grid; grid-template-columns: 1fr; gap: 0; padding: 0 2.5vw;">
                    <div class="cng-col" style="padding: 0 2rem 2rem 0; display: flex; flex-direction: column; justify-content: center; min-height: auto;">
                        <article style="font-family: var(--font-corporate); font-size: clamp(1rem, 1.2vw, 1.1rem); line-height: 1.6; font-weight: 500; color: #444; max-width: 90%; margin: 0;">
                            {content_html}
                        </article>
                    </div>
                </div>
            </section>
        '''
        html = html.replace(old_section, new_section)
    
    with open(os.path.join(base_path, filename), 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Created {filename}")

pages = [
    {
        "filename": "logo-design.html",
        "title": "Logo Design Agency Bangalore | Pixcross",
        "meta_desc": "Pixcross is a premier logo design and branding agency in Bangalore. We create memorable, strategy-driven brand identities for growing businesses.",
        "heading": "LOGO DESIGN",
        "content_html": """
            <h2>Crafting Memorable Brand Identities in Bangalore</h2>
            <p>At Pixcross, we understand that a logo is more than just a graphic; it's the visual cornerstone of your brand. As a leading <strong>Logo Design Agency in Bangalore</strong>, we specialize in creating strategy-driven, timeless logos that resonate with your target audience.</p>
            <h3>Our Logo Design Process</h3>
            <ul>
                <li><strong>Discovery & Strategy:</strong> Understanding your core values and market positioning.</li>
                <li><strong>Conceptualization:</strong> Sketching and exploring diverse visual directions.</li>
                <li><strong>Refinement:</strong> Perfecting typography, color palettes, and scalability.</li>
                <li><strong>Delivery:</strong> Providing comprehensive brand guidelines and assets.</li>
            </ul>
            <p>Whether you're a startup looking for your first identity or an established brand needing a refresh, our custom logo design services ensure you stand out in a crowded market.</p>
        """
    },
    {
        "filename": "web-design.html",
        "title": "Website Design Agency Bangalore | Pixcross",
        "meta_desc": "Modern, high-performance web design agency in Bangalore. We craft responsive, strategy-driven websites for growing brands.",
        "heading": "WEB DESIGN",
        "content_html": """
            <h2>High-Performance Web Design Services</h2>
            <p>Your website is your digital storefront. Pixcross is a top-tier <strong>Web Design Agency in Bangalore</strong> focused on building fast, modern, and highly interactive digital experiences.</p>
            <h3>Why Choose Pixcross for Web Design?</h3>
            <p>We combine striking aesthetics with flawless technical execution. From custom CSS animations to semantic HTML for optimal SEO, we build websites that don't just look good—they convert.</p>
            <ul>
                <li>Responsive, mobile-first layouts</li>
                <li>Optimized Core Web Vitals for lightning-fast speeds</li>
                <li>Custom integrations and scalable architecture</li>
            </ul>
            <p>Partner with us to build a digital presence that truly reflects the quality of your business.</p>
        """
    },
    {
        "filename": "ui-ux-design.html",
        "title": "UI/UX Design Agency Bangalore | Pixcross",
        "meta_desc": "Top UI/UX design agency in Bangalore. We design intuitive, user-centric interfaces and digital experiences that drive engagement.",
        "heading": "UI/UX DESIGN",
        "content_html": """
            <h2>User-Centric UI/UX Design</h2>
            <p>Great design solves problems. As a specialized <strong>UI/UX Design Agency in Bangalore</strong>, Pixcross focuses on creating intuitive, frictionless user journeys for web and mobile applications.</p>
            <h3>Our Approach to UI/UX</h3>
            <p>We blend user psychology with modern visual systems. By focusing on user flows, wireframing, and interactive prototyping, we ensure every interaction is meaningful.</p>
            <ul>
                <li>User Research & Wireframing</li>
                <li>Interactive Prototyping</li>
                <li>High-Fidelity Interface Design</li>
                <li>Usability Testing</li>
            </ul>
        """
    },
    {
        "filename": "blog.html",
        "title": "Design Blog & Insights | Pixcross",
        "meta_desc": "Read the latest insights on logo design, web development, and UI/UX from Pixcross, a leading design agency in Bangalore.",
        "heading": "BLOG & INSIGHTS",
        "content_html": """
            <h2>Latest Thoughts on Design & Tech</h2>
            <p>Welcome to the Pixcross Insights blog. Here we share our expertise on modern web design, brand strategy, and the future of digital experiences.</p>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 2rem; margin-top: 2rem;">
                <div style="background: #1e1e1e; padding: 2rem; border-radius: 8px;">
                    <h3 style="color: #ccff00; margin-top: 0;">How Much Does Logo Design Cost in India?</h3>
                    <p style="color: #fff;">A comprehensive guide to understanding pricing, value, and what to expect when hiring a design agency.</p>
                </div>
                <div style="background: #1e1e1e; padding: 2rem; border-radius: 8px;">
                    <h3 style="color: #ccff00; margin-top: 0;">Core Web Vitals & Web Design</h3>
                    <p style="color: #fff;">Why beautiful websites must also be fast, and how we optimize for performance.</p>
                </div>
            </div>
        """
    }
]

for page in pages:
    generate_page(page["filename"], page["title"], page["meta_desc"], page["content_html"], page["heading"])
