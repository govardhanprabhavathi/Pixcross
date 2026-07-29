import os

base_path = r"c:\Users\Govardhan\Documents\GitHub\myagencyweb"
index_path = os.path.join(base_path, "index.html")
contact_path = os.path.join(base_path, "contact.html")

# 1. Update index.html
with open(index_path, 'r', encoding='utf-8') as f:
    index_html = f.read()

index_schema = '''
    <!-- JSON-LD AEO Schema -->
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@graph": [
        {
          "@type": "Organization",
          "@id": "https://pixcross.com/#organization",
          "name": "Pixcross",
          "url": "https://pixcross.com/",
          "logo": "https://pixcross.com/android-chrome-512x512.png",
          "contactPoint": {
            "@type": "ContactPoint",
            "email": "PIXCROSSTUDIO@GMAIL.COM",
            "contactType": "customer service"
          }
        },
        {
          "@type": "LocalBusiness",
          "@id": "https://pixcross.com/#localbusiness",
          "name": "Pixcross Web Design Agency",
          "image": "https://pixcross.com/assets/og-image.jpg",
          "address": {
            "@type": "PostalAddress",
            "addressLocality": "Bangalore",
            "addressRegion": "Karnataka",
            "addressCountry": "IN"
          },
          "telephone": "+919380519172",
          "url": "https://pixcross.com/"
        },
        {
          "@type": "FAQPage",
          "mainEntity": [
            {
              "@type": "Question",
              "name": "What does Pixcross do?",
              "acceptedAnswer": {
                "@type": "Answer",
                "text": "Pixcross is a creative web design agency specializing in modern websites, branding, UI/UX design, and digital experiences for growing brands."
              }
            },
            {
              "@type": "Question",
              "name": "Where is Pixcross located?",
              "acceptedAnswer": {
                "@type": "Answer",
                "text": "Pixcross is based in Bangalore, Karnataka, India."
              }
            },
            {
              "@type": "Question",
              "name": "What kind of services do you offer?",
              "acceptedAnswer": {
                "@type": "Answer",
                "text": "We offer UI/UX design, brand identity, social media design, logos, event creatives, packaging, merchandise, and creative strategy."
              }
            }
          ]
        }
      ]
    }
    </script>
'''

if '<!-- JSON-LD AEO Schema -->' not in index_html:
    index_html = index_html.replace('</head>', index_schema + '</head>')

# Add HTML FAQ section before footer in index.html
faq_html = '''
            <!-- FAQ Section for AEO -->
            <section class="faq-section" style="padding: 10vh 5vw; background-color: #1e1e1e; color: #fff;">
                <div style="max-width: 800px; margin: 0 auto;">
                    <h2 style="font-family: 'Montserrat', sans-serif; font-size: clamp(2rem, 5vw, 4rem); font-weight: 900; color: #ccff00; margin-bottom: 2rem; text-transform: uppercase;">FREQUENTLY ASKED QUESTIONS</h2>
                    
                    <div style="margin-bottom: 1.5rem; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom: 1.5rem;">
                        <h3 style="font-family: 'Montserrat', sans-serif; font-size: 1.5rem; font-weight: 700; margin-bottom: 0.5rem;">What does Pixcross do?</h3>
                        <p style="font-family: var(--font-corporate); font-size: 1rem; color: #d0d0d0; line-height: 1.6;">Pixcross is a creative web design agency specializing in modern websites, branding, UI/UX design, and digital experiences for growing brands.</p>
                    </div>
                    
                    <div style="margin-bottom: 1.5rem; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom: 1.5rem;">
                        <h3 style="font-family: 'Montserrat', sans-serif; font-size: 1.5rem; font-weight: 700; margin-bottom: 0.5rem;">Where is Pixcross located?</h3>
                        <p style="font-family: var(--font-corporate); font-size: 1rem; color: #d0d0d0; line-height: 1.6;">Pixcross is a web design and branding agency based in Bangalore, Karnataka, India.</p>
                    </div>
                    
                    <div style="margin-bottom: 1.5rem;">
                        <h3 style="font-family: 'Montserrat', sans-serif; font-size: 1.5rem; font-weight: 700; margin-bottom: 0.5rem;">What kind of services do you offer?</h3>
                        <p style="font-family: var(--font-corporate); font-size: 1rem; color: #d0d0d0; line-height: 1.6;">We offer UI/UX design, brand identity, social media design, logos, event creatives, packaging, merchandise, and creative strategy.</p>
                    </div>
                </div>
            </section>
'''

if '<!-- FAQ Section for AEO -->' not in index_html:
    index_html = index_html.replace('<!-- Footer Section -->', faq_html + '\n            <!-- Footer Section -->')

with open(index_path, 'w', encoding='utf-8') as f:
    f.write(index_html)


# 2. Update contact.html
with open(contact_path, 'r', encoding='utf-8') as f:
    contact_html = f.read()

contact_schema = '''
    <!-- JSON-LD Contact Schema -->
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "ContactPage",
      "name": "Contact Pixcross",
      "description": "Get in touch with Pixcross for modern web design and branding in Bangalore.",
      "url": "https://pixcross.com/contact.html"
    }
    </script>
'''

if '<!-- JSON-LD Contact Schema -->' not in contact_html:
    contact_html = contact_html.replace('</head>', contact_schema + '</head>')
    
with open(contact_path, 'w', encoding='utf-8') as f:
    f.write(contact_html)

print("Schema markup and FAQ section added successfully.")
