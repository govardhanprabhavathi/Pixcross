import os

js_path = r"c:\Users\Govardhan\Documents\GitHub\myagencyweb\js\script.js"

faq_js = """
// FAQ Accordion Logic
document.addEventListener('DOMContentLoaded', () => {
    const faqItems = document.querySelectorAll('.faq-item');
    
    faqItems.forEach(item => {
        item.addEventListener('toggle', (event) => {
            if (item.open) {
                // Close other items
                faqItems.forEach(otherItem => {
                    if (otherItem !== item && otherItem.open) {
                        otherItem.removeAttribute('open');
                    }
                });
            }
        });
    });
});
"""

with open(js_path, 'a', encoding='utf-8') as f:
    f.write(faq_js)

print("Appended FAQ JS.")
