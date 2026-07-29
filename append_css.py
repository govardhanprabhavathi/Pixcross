import os

css_path = r"c:\Users\Govardhan\Documents\GitHub\myagencyweb\css\style.css"

faq_css = """
/* ==========================================================================
   FAQ Accordion Styles
   ========================================================================== */
.faq-accordion-container {
    margin-top: 2rem;
    margin-bottom: 2rem;
}

.faq-item {
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    padding: 1.5rem 0;
}

.faq-item:first-child {
    border-top: 1px solid rgba(255, 255, 255, 0.1);
}

.faq-question {
    font-family: 'Montserrat', sans-serif;
    font-size: clamp(1rem, 2vw, 1.4rem);
    font-weight: 700;
    color: #ccff00;
    text-transform: uppercase;
    letter-spacing: -0.5px;
    cursor: pointer;
    list-style: none; /* Hide default marker */
    position: relative;
    padding-right: 2rem;
    transition: color 0.3s ease;
}

/* Hide default marker for webkit */
.faq-question::-webkit-details-marker {
    display: none;
}

.faq-question:hover {
    color: #fff;
}

/* Custom + icon */
.faq-question::after {
    content: '+';
    position: absolute;
    right: 0;
    top: 50%;
    transform: translateY(-50%);
    font-size: 1.5rem;
    font-weight: 300;
    color: #d0d0d0;
    transition: transform 0.3s ease;
}

/* Change to - when open */
.faq-item[open] .faq-question::after {
    content: '−'; /* Using minus sign, not hyphen */
    transform: translateY(-50%) rotate(180deg);
    color: #ccff00;
}

.faq-answer {
    padding-top: 1rem;
}

.faq-answer p {
    font-family: var(--font-corporate);
    font-size: clamp(0.9rem, 1.2vw, 1rem);
    color: #d0d0d0;
    line-height: 1.6;
    font-weight: 500;
    margin: 0;
    max-width: 90%;
}
"""

with open(css_path, 'a', encoding='utf-8') as f:
    f.write(faq_css)

print("Appended FAQ CSS.")
