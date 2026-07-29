import os

js_path = r"c:\Users\Govardhan\Documents\GitHub\myagencyweb\js\script.js"

video_js = """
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
"""

with open(js_path, 'a', encoding='utf-8') as f:
    f.write(video_js)

print("Appended video auto-play JS.")
