document.addEventListener('DOMContentLoaded', () => {
    // Prevent scrolling during preloader
    document.body.style.overflow = 'hidden';

    // Pixel Wipe Preloader Animation
    const pixelPreloader = document.getElementById('pixel-preloader');
    const pixelGrid = document.getElementById('pixel-grid');
    if (pixelPreloader && pixelGrid) {
        const blockSize = 20; // Reduced size to significantly increase the number of pixels
        const cols = Math.ceil(window.innerWidth / blockSize);
        const rows = Math.ceil(window.innerHeight / blockSize);
        
        // Generate 2D grid of blocks
        for (let r = 0; r < rows; r++) {
            for (let c = 0; c < cols; c++) {
                const block = document.createElement('div');
                block.classList.add('pixel-block');
                
                // Calculate size based on exact viewport percentages to perfectly fill the screen
                block.style.width = `${100 / cols}vw`;
                block.style.height = `${100 / rows}vh`;
                
                // Delay calculation: Bottom rows disappear first, plus randomness for jagged edges
                const rowFromBottom = (rows - 1) - r;
                const baseDelay = rowFromBottom * 0.02; // 20ms stagger per row (reduced because there are more rows)
                const randomDelay = Math.random() * 0.2; // Up to 200ms randomness
                
                block.style.transitionDelay = `${baseDelay + randomDelay}s`;
                pixelGrid.appendChild(block);
            }
        }

        // Animation Sequence
        // 1. Wait 2.5s for text to fully pan up and blur in
        setTimeout(() => {
            // 2. Fade out the text
            pixelPreloader.classList.add('text-fade-out');
            
            // 3. Wait 0.4s for text to fade, then trigger the 2D wipe
            setTimeout(() => {
                pixelPreloader.classList.add('wipe-active');
                
                // 4. Calculate exactly when the very last pixel will finish animating, then hide preloader
                const maxTime = (rows * 0.02 + 0.2 + 0.05) * 1000 + 100;
                setTimeout(() => {
                    pixelPreloader.style.display = 'none';
                    // Re-enable scrolling
                    document.body.style.overflow = 'auto';
                }, maxTime);
                
            }, 400);
            
        }, 2500);
    }

    // Menu button interaction
    const menuBtn = document.querySelector('.menu-btn');
    
    menuBtn.addEventListener('click', () => {
        // Toggle menu logic will go here
        console.log('Menu clicked');
        // Add a small animation to the icon
        menuBtn.classList.toggle('active');
    });

    // Handle scroll events for glassy header, logo scaling, and text fade
    const header = document.querySelector('.glassy-header');
    const heroLogo = document.querySelector('.hero-logo');
    const heroText = document.querySelector('.hero-negative-text');
    const heroRollingText = document.querySelector('.hero-rolling-text');
    const heroSection = document.getElementById('heroSection');
    
    window.addEventListener('scroll', () => {
        const scrollY = window.scrollY;
        
        // Header styling
        if (scrollY > 50) {
            header.style.background = 'rgba(60, 55, 65, 0.8)';
            header.style.boxShadow = '0 4px 30px rgba(0, 0, 0, 0.5)';
        } else {
            header.style.background = 'rgba(60, 55, 65, 0.4)';
            header.style.boxShadow = 'none';
        }

        // Calculate progress for hero animations based on scrolling through the hero section
        const maxScroll = heroSection ? (heroSection.offsetHeight - window.innerHeight) : 1000;
        let progress = scrollY / maxScroll;
        if (progress > 1) progress = 1;
        if (progress < 0) progress = 0;

        // Logo width (Responsive start and scale factors)
        const isMobile = window.innerWidth <= 768;
        const startWidth = isMobile ? 50 : 20;
        const widthScale = isMobile ? 30 : 10;
        const currentWidth = startWidth + (widthScale * progress);
        if (heroLogo) heroLogo.style.width = `${currentWidth}vw`;

        // Text blurs and fades out immediately after two scrolls (around 150px)
        if (heroText) {
            if (scrollY > 150) {
                heroText.style.opacity = '0';
                heroText.style.filter = 'blur(15px)';
            } else {
                heroText.style.opacity = '1';
                heroText.style.filter = 'blur(0px)';
            }
        }

        // Rolling text animation
        // Starts after the first text blurs out (progress > 0.15)
        if (heroRollingText) {
            const startProgress = 0.15;
            if (progress > startProgress) {
                const normalizedProgress = (progress - startProgress) / (1 - startProgress);
                // Move from left: 100% (which is 0vw translation) to far left (e.g. -200vw)
                const translateX = -(normalizedProgress * 300); 
                
                heroRollingText.style.transform = `translateY(calc(-50% - 10px)) translateX(${translateX}vw)`;
            } else {
                heroRollingText.style.transform = `translateY(calc(-50% - 10px)) translateX(0vw)`;
            }
        }
    });
});
