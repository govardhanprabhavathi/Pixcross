document.addEventListener('DOMContentLoaded', () => {
    // Prevent scrolling during preloader
    // document.body.style.overflow = 'hidden'; // Disabled

    // Homepage Preloader Animation
    const hpPreloader = document.getElementById('hpPreloader');
    const hpPreloaderBg = document.getElementById('hpPreloaderBg');
    const hpWipePanels = hpPreloader ? hpPreloader.querySelectorAll('.hp-wipe-panel') : [];
    const hpPreloaderText = document.getElementById('hpPreloaderText');

    if (hpPreloader && hpWipePanels.length > 0) {
        document.body.style.overflow = 'hidden';

        // Ensure panels start at bottom
        hpWipePanels.forEach(panel => {
            panel.style.transition = 'none';
            panel.style.transform = 'translateY(100%)';
        });

        // Trigger reflow
        void hpWipePanels[0].offsetWidth;

        setTimeout(() => {
            // 1. Slide panels up to cover (0%)
            hpWipePanels.forEach((panel, index) => {
                panel.style.transition = `transform 0.6s cubic-bezier(0.85, 0, 0.15, 1) ${index * 0.1}s`;
                panel.style.transform = 'translateY(0%)';
            });

            // 2. When covered, hide white BG and show text
            setTimeout(() => {
                if (hpPreloaderBg) hpPreloaderBg.style.display = 'none'; // Hide white background so we see website when green leaves

                if (hpPreloaderText) {
                    hpPreloaderText.classList.add('is-visible');
                }

                // 3. Wait a moment, hide text
                setTimeout(() => {
                    if (hpPreloaderText) {
                        hpPreloaderText.classList.remove('is-visible');
                    }

                    // 4. Slide panels up to reveal (-100%)
                    setTimeout(() => {
                        hpWipePanels.forEach((panel, index) => {
                            panel.style.transform = 'translateY(-100%)';
                        });

                        const heroLogoContainer = document.querySelector('.hero-logo-container');
                        if (heroLogoContainer) {
                            heroLogoContainer.classList.add('is-visible');
                            heroLogoContainer.style.opacity = '1';
                            heroLogoContainer.style.visibility = 'visible';
                        }

                        // 5. Cleanup
                        setTimeout(() => {
                            hpPreloader.style.display = 'none';
                            document.body.style.overflow = '';
                            if (heroLogoContainer) {
                                heroLogoContainer.classList.add('is-visible');
                                heroLogoContainer.style.opacity = '1';
                                heroLogoContainer.style.visibility = 'visible';
                            }
                            // Dispatch scroll event to fix any sticky states
                            window.dispatchEvent(new Event('scroll'));
                        }, 900);
                    }, 300); // Wait for text fade out
                }, 1000); // Text visible duration
            }, 900); // Time to cover screen
        }, 500); // Initial delay to show the solid white screen before green wipes up
    } else {
        const heroLogoContainer = document.querySelector('.hero-logo-container');
        if (heroLogoContainer) {
            heroLogoContainer.classList.add('is-visible');
            heroLogoContainer.style.opacity = '1';
            heroLogoContainer.style.visibility = 'visible';
        }
    }

    // Menu Interaction with Staggered Wipe & Glitch
    const menuBtn = document.querySelector('.menu-btn');
    const fsMenu = document.getElementById('fsMenu');
    const fsMenuContent = document.getElementById('fsMenuContent');
    const fsMenuClose = document.getElementById('fsMenuClose');
    const wipeContainer = document.getElementById('menuWipeContainer');
    let wipePanels = wipeContainer ? wipeContainer.querySelectorAll('.menu-wipe-panel') : [];

    let isMenuAnimating = false;

    // Helper: Staggered Wipe Up Animation
    const playWipeAnimation = (callbackAtCover, callbackAtEnd) => {
        if (!wipePanels.length || isMenuAnimating) return;
        isMenuAnimating = true;

        // Reset panels to bottom
        wipePanels.forEach(panel => {
            panel.style.transition = 'none';
            panel.style.transform = 'translateY(100%)';
        });

        // Force reflow
        void wipePanels[0].offsetWidth;

        // Animate up to cover
        wipePanels.forEach((panel, index) => {
            panel.style.transition = `transform 0.6s cubic-bezier(0.85, 0, 0.15, 1) ${index * 0.1}s`;
            panel.style.transform = 'translateY(0%)';
        });

        // When fully covered (0.6s + 0.3s max delay = 0.9s)
        setTimeout(() => {
            if (callbackAtCover) callbackAtCover();

            // Animate up to reveal
            wipePanels.forEach((panel, index) => {
                panel.style.transform = 'translateY(-100%)';
            });

            // When fully revealed
            setTimeout(() => {
                isMenuAnimating = false;
                if (callbackAtEnd) callbackAtEnd();
            }, 900);
        }, 900);
    };

    const scrambleText = (element, newText, duration = 300) => {
        if (!element) return;
        const chars = '!<>-_\\/[]{}—=+*^?#________';
        const oldText = element.innerText;
        const length = Math.max(oldText.length, newText.length);
        let frame = 0;
        const totalFrames = Math.floor(duration / 16);

        const update = () => {
            let output = '';
            for (let i = 0; i < length; i++) {
                if (frame > totalFrames * (i / length) * 0.5) {
                    if (i < newText.length) {
                        output += newText[i];
                    }
                } else {
                    output += chars[Math.floor(Math.random() * chars.length)];
                }
            }
            element.innerText = output;

            if (frame < totalFrames) {
                frame++;
                requestAnimationFrame(update);
            } else {
                element.innerText = newText;
            }
        };

        update();
    };

    menuBtn.addEventListener('click', () => {
        if (isMenuAnimating) return;

        const isOpening = !fsMenu.classList.contains('is-active');
        const menuBtnText = menuBtn.querySelector('.menu-text');

        if (isOpening) {
            menuBtn.classList.add('active');
            playWipeAnimation(
                () => {
                    fsMenu.classList.add('is-active');
                    if (menuBtnText) scrambleText(menuBtnText, 'CLOSE');
                },
                () => { }
            );
        } else {
            menuBtn.classList.remove('active');

            // Trigger Glitch on content before wiping
            fsMenuContent.classList.add('glitch-effect');
            if (menuBtnText) scrambleText(menuBtnText, 'MENU');

            setTimeout(() => {
                playWipeAnimation(
                    () => {
                        fsMenu.classList.remove('is-active');
                        fsMenuContent.classList.remove('glitch-effect');
                    },
                    () => { }
                );
            }, 300);
        }
    });

    // Handle scroll events for logo scaling and text fade
    const heroLogo = document.querySelector('.hero-logo');
    const heroText = document.querySelector('.hero-negative-text');
    const heroRollingText = document.querySelector('.hero-rolling-text');
    const heroSection = document.getElementById('heroSection');

    window.addEventListener('scroll', () => {
        const scrollY = window.scrollY;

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

        // Text blurs and fades out based on relative scroll progress rather than hardcoded pixels
        if (heroText) {
            if (progress > 0.08) {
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
                // Dynamically determine translation distance based on actual text width
                const maxTranslate = (heroRollingText.scrollWidth / window.innerWidth * 100) + 100; // Text width + 100vw to slide off completely
                const translateX = -(normalizedProgress * maxTranslate);

                heroRollingText.style.setProperty('--roll-x', `${translateX}vw`);
            } else {
                heroRollingText.style.setProperty('--roll-x', `0vw`);
            }
        }
    });

    // Who We Are Scroll Text Fill Animation - Letter by Letter
    const scrollFillText = document.getElementById('scrollFillText');
    if (scrollFillText) {
        const text = scrollFillText.innerText;
        scrollFillText.innerHTML = '';
        scrollFillText.style.background = 'none';
        scrollFillText.style.webkitTextFillColor = 'initial';
        scrollFillText.style.color = '#d0d0d0'; // initial fallback

        const words = text.split(' ');
        const letters = [];

        words.forEach(word => {
            const wordSpan = document.createElement('span');
            wordSpan.style.display = 'inline-block';
            wordSpan.style.marginRight = '0.25em'; // Space between words

            for (let i = 0; i < word.length; i++) {
                const letterSpan = document.createElement('span');
                letterSpan.innerText = word[i];
                letterSpan.style.color = '#d0d0d0'; // Initial color
                letterSpan.style.transition = 'color 0.15s ease';
                wordSpan.appendChild(letterSpan);
                letters.push(letterSpan);
            }
            scrollFillText.appendChild(wordSpan);
        });

        const totalLetters = letters.length;
        const waveWidth = Math.max(5, totalLetters * 0.35); // 35% of text forms the wave
        const maxScrollProgress = totalLetters + (waveWidth * 2.5); // Ensure wave completely passes

        window.addEventListener('scroll', () => {
            const rect = scrollFillText.getBoundingClientRect();
            const windowHeight = window.innerHeight;

            // Start when top hits bottom of viewport
            const start = windowHeight;
            // Finish when bottom hits middle of viewport
            const end = windowHeight * 0.3;

            let progress = (start - rect.top) / (start - end);
            progress = Math.max(0, Math.min(1, progress));

            const currentFront = progress * maxScrollProgress;

            letters.forEach((letter, index) => {
                const distance = currentFront - index;

                if (distance <= 0) {
                    letter.style.color = '#d0d0d0'; // Ahead of wave: Light grey
                } else if (distance < waveWidth) {
                    letter.style.color = '#ccff00'; // Front of wave: Neon Green
                } else if (distance < waveWidth * 2) {
                    letter.style.color = '#333333'; // Middle of wave: Dark Grey
                } else {
                    letter.style.color = '#000000'; // Passed wave: Black
                }
            });
        });
    }

    // Services Scroll Text Fill
    const servicesText = document.getElementById('servicesScrollText');
    if (servicesText) {
        const text = servicesText.innerText;
        servicesText.innerHTML = '';
        servicesText.style.background = 'none';
        servicesText.style.webkitTextFillColor = 'initial';
        servicesText.style.color = '#d0d0d0';

        const lines = text.split('\n');
        const servicesLetters = [];

        lines.forEach(lineText => {
            if (!lineText.trim()) return;
            const lineSpan = document.createElement('span');
            lineSpan.style.display = 'block'; // Force new line
            const words = lineText.trim().split(' ');

            words.forEach(word => {
                const wordSpan = document.createElement('span');
                wordSpan.style.display = 'inline-block';
                wordSpan.style.marginRight = '0.25em';

                for (let i = 0; i < word.length; i++) {
                    const letterSpan = document.createElement('span');
                    letterSpan.innerText = word[i];
                    letterSpan.style.color = '#d0d0d0';
                    letterSpan.style.transition = 'color 0.15s ease';
                    wordSpan.appendChild(letterSpan);
                    servicesLetters.push(letterSpan);
                }
                lineSpan.appendChild(wordSpan);
            });
            servicesText.appendChild(lineSpan);
        });

        const totalLetters = servicesLetters.length;
        const waveWidth = Math.max(5, totalLetters * 0.35);
        const maxScrollProgress = totalLetters + (waveWidth * 2.5);

        const track = document.getElementById('servicesTrack');

        window.addEventListener('scroll', () => {
            const rect = track.getBoundingClientRect();
            const windowHeight = window.innerHeight;

            // The sticky anchor locks when the top of the track hits 15vh.
            const stickyPoint = windowHeight * 0.15;
            const anchorHeight = servicesText.offsetHeight;
            const scrollableDistance = rect.height - anchorHeight;

            // Distance scrolled past the point where the anchor sticks
            const scrolled = stickyPoint - rect.top;

            // Phase 1: Text Fill (0vh to 100vh of scroll)
            const fillStart = 0;
            const fillEnd = windowHeight * 1.0; // Fill over 1 full viewport of scrolling
            let fillProgress = 0;
            if (scrolled > fillStart) {
                fillProgress = (scrolled - fillStart) / (fillEnd - fillStart);
                fillProgress = Math.max(0, Math.min(1, fillProgress));
            }

            const currentFront = fillProgress * maxScrollProgress;

            servicesLetters.forEach((letter, index) => {
                const distance = currentFront - index;
                if (distance <= 0) {
                    letter.style.color = '#d0d0d0';
                } else if (distance < waveWidth) {
                    letter.style.color = '#ccff00';
                } else if (distance < waveWidth * 2) {
                    letter.style.color = '#333333';
                } else {
                    letter.style.color = '#000000';
                }
            });
            // Text no longer sticks to top, it stays in middle until track ends, then scrolls up!
        });
    }

    // Intersection Observer for Bento Grid Reveal Blur
    const revealElements = document.querySelectorAll('.reveal-blur');

    const revealOptions = {
        threshold: 0.1,
        rootMargin: "0px 0px -100px 0px"
    };

    const revealObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach((entry, index) => {
            if (entry.isIntersecting) {
                // Add staggered delay based on order
                setTimeout(() => {
                    entry.target.classList.add('visible');
                }, index * 150); // 150ms delay between each tile

                observer.unobserve(entry.target);
            }
        });
    }, revealOptions);

    revealElements.forEach(el => {
        revealObserver.observe(el);
    });

    // One-Way Title Fill Animation Function
    function applyOneTimeScrollFill(elementId) {
        const titleElement = document.getElementById(elementId);
        if (!titleElement) return;

        const text = titleElement.innerText;
        titleElement.innerHTML = '';
        titleElement.style.background = 'none';
        titleElement.style.webkitTextFillColor = 'initial';
        titleElement.style.color = '#d0d0d0'; // initial fallback

        const words = text.split(' ');
        const letters = [];

        words.forEach(word => {
            const wordSpan = document.createElement('span');
            wordSpan.style.display = 'inline-block';
            wordSpan.style.marginRight = '0.25em';

            for (let i = 0; i < word.length; i++) {
                const letterSpan = document.createElement('span');
                letterSpan.innerText = word[i];
                letterSpan.style.color = '#d0d0d0'; // Initial color
                letterSpan.style.transition = 'color 0.15s ease';
                wordSpan.appendChild(letterSpan);
                letters.push(letterSpan);
            }
            titleElement.appendChild(wordSpan);
        });

        const totalLetters = letters.length;
        const waveWidth = Math.max(3, totalLetters * 0.35);
        const maxScrollProgress = totalLetters + (waveWidth * 2.5);
        let highestProgress = 0; // Track the maximum progress reached

        window.addEventListener('scroll', () => {
            const rect = titleElement.getBoundingClientRect();
            const windowHeight = window.innerHeight;

            const start = windowHeight;
            const end = windowHeight * 0.4; // Finishes filling when 40% from top

            let currentProgress = (start - rect.top) / (start - end);
            currentProgress = Math.max(0, Math.min(1, currentProgress));

            // Only allow progress to move forward
            if (currentProgress > highestProgress) {
                highestProgress = currentProgress;
            }

            const currentFront = highestProgress * maxScrollProgress;

            letters.forEach((letter, index) => {
                const distance = currentFront - index;

                if (distance <= 0) {
                    letter.style.color = '#d0d0d0'; // Ahead: Light grey
                } else if (distance < waveWidth) {
                    letter.style.color = '#ccff00'; // Front: Neon Green
                } else if (distance < waveWidth * 2) {
                    letter.style.color = '#333333'; // Middle: Dark Grey
                } else {
                    letter.style.color = '#000000'; // Passed: Black
                }
            });
        });
    }

    applyOneTimeScrollFill('whoWeAreTitle');
    applyOneTimeScrollFill('swTitle');
    applyOneTimeScrollFill('wcuTitle');
    applyOneTimeScrollFill('testTitle');
    applyOneTimeScrollFill('roTitleFill');
    applyOneTimeScrollFill('fTitleFill');

    // Selected Work Carousel
    const swSlides = document.querySelectorAll('.sw-slide');
    if (swSlides.length > 0) {
        let currentIndex = 0;
        const totalSlides = swSlides.length;

        function updateCarousel() {
            swSlides.forEach((slide, index) => {
                slide.className = 'sw-slide'; // Reset classes

                // Calculate relative positions
                let diff = (index - currentIndex + totalSlides) % totalSlides;

                if (diff === 0) {
                    slide.classList.add('active');
                } else if (diff === 1) {
                    slide.classList.add('next');
                } else if (diff === totalSlides - 1) {
                    slide.classList.add('prev');
                } else if (diff === 2) {
                    slide.classList.add('hidden-right');
                } else {
                    slide.classList.add('hidden-left');
                }
            });
        }

        // Initialize
        updateCarousel();

        // Auto switch every 2.8s (2s stay + 0.8s transition)
        setInterval(() => {
            currentIndex = (currentIndex + 1) % totalSlides;
            updateCarousel();
        }, 2800);
    }

    // Why Choose Us Section Logic
    const wcuSection = document.getElementById('wcuSection');
    const wcuCurveFill = document.getElementById('wcuCurveFill');
    const wcuCurveBase = document.getElementById('wcuCurveBase');
    const wcuDots = document.querySelectorAll('.wcu-dot');
    const wcuDynamicText = document.getElementById('wcuDynamicText');

    if (wcuSection && wcuCurveFill && wcuCurveBase && wcuDots.length > 0 && wcuDynamicText) {
        const wcuTexts = [
            "Strategy-driven design",
            "Fast turnaround",
            "Pixel-perfect execution",
            "Modern aesthetics",
            "Scalable systems",
            "Consistent branding"
        ];

        let activeDotIndex = -1;
        let isAnimatingOut = false;
        let letterSpans = [];
        let totalLetters = 0;
        let waveWidth = 0;
        let maxScrollProgress = 0;

        // Dot milestones along the SVG path - equally spaced by 16% arc length
        const dotMilestones = [0.1, 0.26, 0.42, 0.58, 0.74, 0.9];

        let curveLength = 0;

        function positionDots() {
            curveLength = wcuCurveBase.getTotalLength();
            wcuCurveFill.style.strokeDasharray = curveLength;
            wcuDots.forEach((dot, index) => {
                const point = wcuCurveBase.getPointAtLength(curveLength * dotMilestones[index]);
                dot.setAttribute('cx', point.x);
                dot.setAttribute('cy', point.y);
            });
        }

        // Initial positioning
        positionDots();
        window.addEventListener('resize', () => {
            positionDots();
            window.dispatchEvent(new Event('scroll'));
        });

        function setupTextFill(text) {
            wcuDynamicText.innerHTML = '';
            if (!text) {
                letterSpans = [];
                totalLetters = 0;
                waveWidth = 0;
                maxScrollProgress = 0;
                return;
            }

            const words = text.split(' ');
            letterSpans = [];

            words.forEach((word, index) => {
                const wordSpan = document.createElement('span');
                wordSpan.style.display = 'inline-block';
                if (index < words.length - 1) {
                    wordSpan.style.marginRight = '0.3em';
                }

                for (let i = 0; i < word.length; i++) {
                    const letterSpan = document.createElement('span');
                    letterSpan.innerText = word[i];
                    letterSpan.style.color = '#d0d0d0'; // Initial color
                    letterSpan.style.transition = 'color 0.15s ease';
                    wordSpan.appendChild(letterSpan);
                    letterSpans.push(letterSpan);
                }
                wcuDynamicText.appendChild(wordSpan);
            });

            totalLetters = letterSpans.length;
            waveWidth = Math.max(3, totalLetters * 0.35);
            maxScrollProgress = totalLetters + (waveWidth * 2.5);
        }

        // Initialize with empty text
        setupTextFill('');
        activeDotIndex = -1;

        window.addEventListener('scroll', () => {
            const rect = wcuSection.getBoundingClientRect();
            const windowHeight = window.innerHeight;

            const totalScroll = rect.height - windowHeight;
            let progress = -rect.top / totalScroll;
            progress = Math.max(0, Math.min(1, progress));

            // Animate SVG line fill (drawing black line over neon green)
            wcuCurveFill.style.strokeDashoffset = curveLength - (curveLength * progress);

            // Determine active dot based on milestones
            let currentDotIndex = -1;
            for (let i = 0; i < dotMilestones.length; i++) {
                if (progress >= dotMilestones[i]) {
                    currentDotIndex = i;
                }
            }

            // Handle Text Swapping
            if (currentDotIndex !== activeDotIndex) {
                if (!isAnimatingOut) {
                    isAnimatingOut = true;

                    const hasText = wcuDynamicText.innerHTML !== '';

                    if (hasText) {
                        wcuDynamicText.classList.add('wcu-fade-out');
                    }

                    setTimeout(() => {
                        wcuDynamicText.classList.remove('wcu-fade-out');
                        activeDotIndex = currentDotIndex;

                        if (activeDotIndex !== -1) {
                            setupTextFill(wcuTexts[activeDotIndex]);
                        } else {
                            setupTextFill('');
                        }

                        isAnimatingOut = false;
                        window.dispatchEvent(new Event('scroll'));
                    }, hasText ? 300 : 0);
                }
            }

            // Update Dot styling
            wcuDots.forEach((dot, index) => {
                // The dot is activated if progress has passed its milestone
                if (progress >= dotMilestones[index]) {
                    dot.setAttribute('fill', '#ccff00');
                } else {
                    dot.setAttribute('fill', '#000000');
                }
            });

            // Update Color Fill Effect on active text
            if (!isAnimatingOut && letterSpans.length > 0) {
                const startProgress = dotMilestones[activeDotIndex];
                const endProgress = activeDotIndex < 5 ? dotMilestones[activeDotIndex + 1] : 1.0;
                const interval = endProgress - startProgress;

                let localProgress = 0;
                if (progress >= startProgress) {
                    localProgress = (progress - startProgress) / interval;
                }
                localProgress = Math.max(0, Math.min(1, localProgress));

                const currentFront = localProgress * maxScrollProgress;

                letterSpans.forEach((letter, index) => {
                    const distance = currentFront - index;

                    if (distance <= 0) {
                        letter.style.color = '#d0d0d0'; // Ahead: Light grey
                    } else if (distance < waveWidth) {
                        letter.style.color = '#ccff00'; // Front: Neon Green
                    } else if (distance < waveWidth * 2) {
                        letter.style.color = '#333333'; // Middle: Dark Grey
                    } else {
                        letter.style.color = '#000000'; // Passed: Black
                    }
                });
            }
        });
    }

    // Real-time clock for Hire Me card
    const timeTextElement = document.querySelector('#realTimeClock .time-text');
    if (timeTextElement) {
        function updateTime() {
            const now = new Date();
            let hours = now.getHours();
            let minutes = now.getMinutes();
            const ampm = hours >= 12 ? 'PM' : 'AM';
            hours = hours % 12;
            hours = hours ? hours : 12; // the hour '0' should be '12'
            minutes = minutes < 10 ? '0' + minutes : minutes;
            const strTime = hours + ':' + minutes + ampm + ' IST';
            timeTextElement.textContent = strTime;
        }
        updateTime();
        setInterval(updateTime, 1000); // Update every second
    }

    // Newsletter Form Submission Logic
    const newsletterForm = document.getElementById('newsletterForm');
    const fSubmitBtn = document.getElementById('fSubmitBtn');

    if (newsletterForm && fSubmitBtn) {
        newsletterForm.addEventListener('submit', (e) => {
            e.preventDefault(); // Prevent page reload

            const nameInput = document.getElementById('fName');
            const emailInput = document.getElementById('fEmail');
            const termsInput = document.getElementById('fTerms');

            // Basic validation check
            if (nameInput.value.trim() !== '' && emailInput.checkValidity() && termsInput.checked) {

                // Update Button State to 'THANK YOU'
                fSubmitBtn.classList.add('success');
                const btnText = fSubmitBtn.querySelector('.f-btn-text');
                if (btnText) {
                    btnText.textContent = 'THANK YOU';
                }

                // Blast Party Pops (Confetti)
                if (typeof confetti === 'function') {
                    confetti({
                        particleCount: 150,
                        spread: 100,
                        origin: { y: 0.6 },
                        colors: ['#ccff00', '#1e1e1e', '#ffffff'],
                        zIndex: 10000
                    });
                }

                // Disable inputs to prevent resubmission
                nameInput.disabled = true;
                emailInput.disabled = true;
                termsInput.disabled = true;
                fSubmitBtn.style.pointerEvents = 'none';
            }
        });
    }
});


// ASCII Art Generator for PIXCROSS
const asciiContainer = document.getElementById('asciiArtContainer');
if (asciiContainer) {
    const cols = 150;
    const rows = 35;
    const canvas = document.createElement('canvas');
    canvas.width = cols;
    canvas.height = rows;
    const ctx = canvas.getContext('2d');

    ctx.fillStyle = 'white';
    ctx.fillRect(0, 0, cols, rows);

    // Calculate perfect font size
    ctx.font = '900 100px "Arial Black", Arial, sans-serif';
    const textWidth = ctx.measureText('PIXCROSS').width;
    const scale = (cols - 10) / textWidth;
    const finalFontSize = Math.floor(100 * scale);

    ctx.fillStyle = 'black';
    ctx.font = `900 ${finalFontSize}px "Arial Black", Arial, sans-serif`;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('PIXCROSS', cols / 2, rows / 2 + 2);

    const imageData = ctx.getImageData(0, 0, cols, rows).data;
    const asciiCharsList = '!@#$%^&*()_+-=[]{}|;:,.<>?/0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ';

    let htmlRows = [];

    for (let y = 0; y < rows; y++) {
        let rowHtml = '';
        let hasText = false;
        for (let x = 0; x < cols; x++) {
            const index = (y * cols + x) * 4;
            const r = imageData[index]; // red channel

            if (r < 128) {
                const randomChar = asciiCharsList[Math.floor(Math.random() * asciiCharsList.length)];
                rowHtml += `<span class="tiny-char" data-x="${x}" data-y="${y}">${randomChar}</span>`;
                hasText = true;
            } else {
                rowHtml += ' ';
            }
        }
        if (hasText) {
            htmlRows.push(`<div>${rowHtml}</div>`);
        }
    }

    let html = '<div class="ascii-art-container">' + htmlRows.join('') + '</div>';

    asciiContainer.innerHTML = html;

    // Build character coordinate map for quick nearby lookups
    const charMap = {};
    const tinyChars = asciiContainer.querySelectorAll('.tiny-char');
    tinyChars.forEach(char => {
        charMap[`${char.dataset.x},${char.dataset.y}`] = char;
    });

    if (tinyChars.length > 0) {
        // Continuous flickering
        setInterval(() => {
            const flickerCount = Math.max(1, Math.floor(tinyChars.length * 0.05));
            for (let i = 0; i < flickerCount; i++) {
                const randomSpan = tinyChars[Math.floor(Math.random() * tinyChars.length)];
                randomSpan.innerText = asciiCharsList[Math.floor(Math.random() * asciiCharsList.length)];
            }
        }, 50);

        // Clean nearby glow hover effect
        asciiContainer.addEventListener('mouseover', (e) => {
            if (e.target.classList.contains('tiny-char')) {
                const cx = parseInt(e.target.dataset.x);
                const cy = parseInt(e.target.dataset.y);
                const radius = 2; // Radius of characters to glow

                e.target.innerText = asciiCharsList[Math.floor(Math.random() * asciiCharsList.length)];

                for (let dx = -radius; dx <= radius; dx++) {
                    for (let dy = -radius; dy <= radius; dy++) {
                        const char = charMap[`${cx + dx},${cy + dy}`];
                        if (char) {
                            char.classList.add('hover-glow');
                            setTimeout(() => {
                                char.classList.remove('hover-glow');
                            }, 300);
                        }
                    }
                }
            }
        });
    }
}

/* ==========================================================================
   Global Page Transitions
   ========================================================================== */
document.addEventListener('DOMContentLoaded', () => {
    let overlay = document.getElementById('pageTransition');
    let p1 = overlay ? overlay.querySelector('.transition-panel') : null;

    if (!overlay) {
        // Fallback in case HTML isn't present
        overlay = document.createElement('div');
        overlay.className = 'page-transition-overlay';
        overlay.id = 'pageTransition';

        p1 = document.createElement('div');
        p1.className = 'transition-panel';

        p1.style.transition = 'none';
        overlay.appendChild(p1);
        document.body.appendChild(overlay);
        overlay.classList.add('is-covering');
    }

    // Double requestAnimationFrame ensures the browser paints the 'is-covering' state 
    // before we apply the transition to 'is-revealing', eliminating glitches.
    requestAnimationFrame(() => {
        requestAnimationFrame(() => {
            // Restore CSS transition
            if (p1) p1.style.transition = '';

            // Trigger the reveal (wipe up)
            overlay.classList.remove('is-covering');
            overlay.classList.add('is-revealing');

            setTimeout(() => {
                overlay.classList.remove('is-revealing');
                // Reset background color in case BFCache restores this page
                document.documentElement.style.backgroundColor = '';
                document.body.style.backgroundColor = '';
            }, 1000);
        });
    });

    // Intercept internal links
    const links = document.querySelectorAll('a');
    links.forEach(link => {
        link.addEventListener('click', (e) => {
            const href = link.getAttribute('href');

            if (!href || href.startsWith('http') || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:')) {
                return;
            }

            if (link.getAttribute('target') === '_blank') {
                return;
            }

            e.preventDefault();

            // Check if navigating to homepage
            const isToHomepage = href === './index.html' || href === 'index.html' || href === '/' || href.endsWith('/index.html');

            if (isToHomepage) {
                // Navigate instantly to homepage so the dedicated white homepage preloader runs immediately,
                // without showing the global neon green overlay first.
                document.documentElement.style.backgroundColor = '#ffffff';
                document.body.style.backgroundColor = '#ffffff';
                window.location.href = href;
                return;
            }

            overlay.classList.remove('is-revealing');
            overlay.classList.add('is-covering');

            setTimeout(() => {
                // Change the entire document background to white exactly when navigating
                // This completely eliminates the white/black browser navigation flash!
                document.documentElement.style.backgroundColor = '#ffffff';
                document.body.style.backgroundColor = '#ffffff';
                window.location.href = href;
            }, 400);
        });
    });

    // Handle BFCache (Back/Forward Cache)
    window.addEventListener('pageshow', (e) => {
        if (e.persisted) {
            overlay.classList.remove('is-covering');
            overlay.classList.add('is-revealing');
            setTimeout(() => {
                overlay.classList.remove('is-revealing');
            }, 1000);
        }
    });

    // Trigger initial scroll to set correct scales
    window.dispatchEvent(new Event('scroll'));

    // ==========================================================================
    // Cookie Banner Logic
    // ==========================================================================
    if (!localStorage.getItem('cookiesConsent')) {
        // Create the banner element
        const cookieBanner = document.createElement('div');
        cookieBanner.className = 'cookie-banner';
        cookieBanner.innerHTML = `
            <div class="cookie-header">
                <svg class="cookie-icon" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#1a1a1a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M12 2a10 10 0 1 0 10 10 4 4 0 0 1-5-5 4 4 0 0 1-5-5"></path>
                    <path d="M8.5 8.5v.01"></path>
                    <path d="M16 12.5v.01"></path>
                    <path d="M12 16v.01"></path>
                    <path d="M11 11v.01"></path>
                    <path d="M16 9v.01"></path>
                </svg>
                <p class="cookie-text">We use cookies to improve your experience.</p>
            </div>
            <div class="cookie-buttons">
                <button class="cookie-btn reject" id="cookieReject">Reject</button>
                <button class="cookie-btn accept" id="cookieAccept">Accept</button>
            </div>
        `;
        document.body.appendChild(cookieBanner);

        // Show banner with a slight delay for smooth entry (Wait for preloader to finish)
        setTimeout(() => {
            cookieBanner.classList.add('show');
        }, 4000);

        // Handle Accept
        document.getElementById('cookieAccept').addEventListener('click', () => {
            localStorage.setItem('cookiesConsent', 'accepted');
            cookieBanner.classList.remove('show');
            setTimeout(() => cookieBanner.remove(), 600); // Wait for transition
        });

        // Handle Reject
        document.getElementById('cookieReject').addEventListener('click', () => {
            localStorage.setItem('cookiesConsent', 'rejected');
            cookieBanner.classList.remove('show');
            setTimeout(() => cookieBanner.remove(), 600); // Wait for transition
        });
    }

    // ==========================================================================
    // Cal.com Integration
    // ==========================================================================
    (function (C, A, L) {
        let p = function (a, ar) { a.q.push(ar); };
        let d = C.document;
        C.Cal = C.Cal || function () {
            let cal = C.Cal; let ar = arguments;
            if (!cal.loaded) {
                cal.ns = {}; cal.q = cal.q || [];
                d.head.appendChild(d.createElement("script")).src = A;
                cal.loaded = true;
            }
            if (ar[0] === L) {
                const api = function () { p(api, arguments); };
                const namespace = ar[1];
                api.q = api.q || [];
                if (typeof namespace === "string") {
                    cal.ns[namespace] = cal.ns[namespace] || api;
                    p(cal.ns[namespace], ar);
                    p(cal, ["initNamespace", namespace]);
                } else p(cal, ar);
                return;
            }
            p(cal, ar);
        };
    })(window, "https://app.cal.com/embed/embed.js", "init");

    Cal("init", { origin: "https://app.cal.com" });

    Cal("ui", {
        styles: { branding: { brandColor: "#ccff00" } },
        hideEventTypeDetails: false,
        layout: "month_view"
    });

    // Prevent page jump for any data-cal-link and trigger blur
    document.addEventListener('click', (e) => {
        if (e.target.closest('[data-cal-link]')) {
            e.preventDefault();

            // Add the blur class slightly delayed so the modal has time to init
            setTimeout(() => {
                document.body.classList.add('cal-modal-open');
            }, 50);

            let iframeFound = false;

            // Poll to detect when Cal.com iframe is closed/removed
            const poll = setInterval(() => {
                const iframes = Array.from(document.querySelectorAll('iframe'));
                const calIframe = iframes.find(ifr => ifr.src.includes('cal.com'));

                if (calIframe) {
                    iframeFound = true;
                    // Check if it or any of its parents are hiddenn
                    let isHidden = false;
                    let parent = calIframe;
                    while (parent && parent !== document.body && parent !== document.documentElement) {
                        const style = window.getComputedStyle(parent);
                        if (
                            style.display === 'none' ||
                            style.visibility === 'hidden' ||
                            style.opacity === '0' ||
                            parent.hasAttribute('hidden') ||
                            (parent.tagName === 'DIALOG' && !parent.open) ||
                            (parent.classList && parent.classList.contains('hidden'))
                        ) {
                            isHidden = true;
                            break;
                        }
                        parent = parent.parentElement;
                    }

                    if (isHidden) {
                        document.body.classList.remove('cal-modal-open');
                        clearInterval(poll);
                    }
                } else if (iframeFound) {
                    // It was found before, but now it's gone from DOM
                    document.body.classList.remove('cal-modal-open');
                    clearInterval(poll);
                }
            }, 300);

            // Safety timeout: if iframe never appears within 10 seconds, clear interval
            setTimeout(() => {
                if (!iframeFound) {
                    clearInterval(poll);
                    document.body.classList.remove('cal-modal-open');
                }
            }, 10000);
        }
    });
});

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

// Force video playback (fixes local loading issues)
document.addEventListener('DOMContentLoaded', () => {
    const videos = document.querySelectorAll('video');
    videos.forEach(video => {
        // Attempt to play explicitly
        const playPromise = video.play();
        if (playPromise !== undefined) {
            playPromise.catch(error => {
                console.log("Autoplay was prevented:", error);
            });
        }
    });
});
