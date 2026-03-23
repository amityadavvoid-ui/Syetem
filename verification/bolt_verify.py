from playwright.sync_api import sync_playwright
import time

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        # Record video
        context = browser.new_context(record_video_dir="verification/videos/")
        page = context.new_page()

        # Go to local server
        page.goto("http://localhost:8080")

        # Set level high enough to spawn particles frequently
        page.evaluate("""
            player = { level: 150, xp: 0, stats: { str: 10, agi: 10, int: 10, vit: 10, will: 10 } };
            localStorage.setItem('solo_player', JSON.stringify(player));
            location.reload();
        """)

        # Wait a bit for page to reload
        time.sleep(1)

        # Increase spawn chance and tick rate just for testing visually to ensure particles spawn and animate
        page.evaluate("""
            clearInterval(particleIntervalId);
            particleIntervalId = setInterval(() => {
                for(let i=0; i<5; i++) spawnParticle();
            }, 100);
        """)

        # Wait for some particles to spawn and animate
        time.sleep(3)

        # Verify activeParticles length is > 0 and animations are running
        particles_count = page.evaluate("activeParticles.length")
        print(f"Active particles: {particles_count}")

        page.screenshot(path="verification/bolt_particles.png")

        context.close()
        browser.close()

if __name__ == "__main__":
    run()
