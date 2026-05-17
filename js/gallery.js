document.addEventListener('DOMContentLoaded', () => {
    const canvas = document.getElementById('galleryCanvas');
    const baseBlock = document.getElementById('baseBlock');

    if (!canvas || !baseBlock) return;

    // 1. Clone the base block 8 times to form a 3x3 grid!
    // The baseBlock is in the grid (we will place it in the center visually later)
    for (let i = 0; i < 8; i++) {
        const clone = baseBlock.cloneNode(true);
        clone.id = `gallery-block-clone-${i}`;
        // Important: Remove IDs from cloned items so we don't have duplicate IDs
        const items = clone.querySelectorAll('.g-item');
        items.forEach(item => {
            if (item.id) item.removeAttribute('id');
        });
        canvas.appendChild(clone);
    }

    // 2. State variables
    let isDragging = false;
    let startX = 0;
    let startY = 0;
    let currentX = 0;
    let currentY = 0;

    // Physics / Momentum
    let targetX = 0;
    let targetY = 0;
    let velX = 0;
    let velY = 0;
    let isScrolling = false;

    // Grid block dimensions
    let blockWidth = baseBlock.getBoundingClientRect().width;
    let blockHeight = baseBlock.getBoundingClientRect().height;

    // Start in the center block of the 3x3 grid
    // The 3x3 grid has total size 3*blockWidth by 3*blockHeight
    // We want the viewport to look at the center block.
    // CSS Grid places them 0,0 to 3,3. We translate to -blockWidth, -blockHeight so we are in the center.
    currentX = -blockWidth;
    currentY = -blockHeight;
    targetX = currentX;
    targetY = currentY;

    // Apply initial transform
    canvas.style.transform = `translate3d(${currentX}px, ${currentY}px, 0)`;

    // Handle window resize
    window.addEventListener('resize', () => {
        blockWidth = baseBlock.getBoundingClientRect().width;
        blockHeight = baseBlock.getBoundingClientRect().height;
    });

    // 3. Render Loop (Momentum & Wrapping)
    function animate() {
        if (!isDragging) {
            // Apply friction (lowered for faster stop)
            velX *= 0.85;
            velY *= 0.85;

            targetX += velX;
            targetY += velY;

            // Stop very small movements
            if (Math.abs(velX) < 0.01) velX = 0;
            if (Math.abs(velY) < 0.01) velY = 0;
        }

        // Smooth interpolation towards target
        currentX += (targetX - currentX) * 0.2;
        currentY += (targetY - currentY) * 0.2;

        // INFINITE WRAP MATH
        // Use while loops to catch very fast scrolling that might jump >1 blockWidth
        while (currentX > -blockWidth * 0.5) {
            currentX -= blockWidth;
            targetX -= blockWidth;
            startX += blockWidth; // Inverse math fixes drag glitch
        }
        while (currentX < -blockWidth * 1.5) {
            currentX += blockWidth;
            targetX += blockWidth;
            startX -= blockWidth; // Inverse math fixes drag glitch
        }

        while (currentY > -blockHeight * 0.5) {
            currentY -= blockHeight;
            targetY -= blockHeight;
            startY += blockHeight; // Inverse math fixes drag glitch
        }
        while (currentY < -blockHeight * 1.5) {
            currentY += blockHeight;
            targetY += blockHeight;
            startY -= blockHeight; // Inverse math fixes drag glitch
        }

        // Apply
        canvas.style.transform = `translate3d(${currentX}px, ${currentY}px, 0)`;

        requestAnimationFrame(animate);
    }
    animate();

    // 4. Drag Events
    const viewport = document.getElementById('galleryViewport');

    function onPointerDown(e) {
        if (e.target.tagName.toLowerCase() === 'a') return; // Allow link clicks if any
        isDragging = true;
        isScrolling = false;

        const clientX = e.touches ? e.touches[0].clientX : e.clientX;
        const clientY = e.touches ? e.touches[0].clientY : e.clientY;

        startX = clientX - targetX;
        startY = clientY - targetY;

        velX = 0;
        velY = 0;
    }

    function onPointerMove(e) {
        if (!isDragging) return;

        const clientX = e.touches ? e.touches[0].clientX : e.clientX;
        const clientY = e.touches ? e.touches[0].clientY : e.clientY;

        const prevX = targetX;
        const prevY = targetY;

        targetX = clientX - startX;
        targetY = clientY - startY;

        // Calculate velocity for momentum
        velX = targetX - prevX;
        velY = targetY - prevY;
    }

    function onPointerUp() {
        isDragging = false;
    }

    // Mouse
    viewport.addEventListener('mousedown', onPointerDown);
    window.addEventListener('mousemove', onPointerMove);
    window.addEventListener('mouseup', onPointerUp);

    // Touch
    viewport.addEventListener('touchstart', onPointerDown, { passive: true });
    window.addEventListener('touchmove', onPointerMove, { passive: true });
    window.addEventListener('touchend', onPointerUp);

    // Trackpad / Wheel Scroll
    viewport.addEventListener('wheel', (e) => {
        isScrolling = true;
        // Don't prevent default if we want to allow pinch zoom, but we'll prevent it to stop browser back/forward swipe
        if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) {
            e.preventDefault();
        }

        // Apply delta directly to target for smooth interpolated scrolling
        // This relies on the animate() loop's lerp for smoothness, avoiding runaway velocity
        targetX -= e.deltaX * 1.2;
        targetY -= e.deltaY * 1.2;
        
        // Zero out drag velocity so it doesn't conflict
        velX = 0;
        velY = 0;
    }, { passive: false });

});
