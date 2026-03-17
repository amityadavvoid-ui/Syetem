from playwright.sync_api import sync_playwright
import time

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()

    # Catch errors early
    errors = []
    page.on("pageerror", lambda err: errors.append(err.message))

    page.goto("http://localhost:8080")

    # Wait for UI to load and particles to start spawning
    page.wait_for_selector("#bgParticles")

    # Increase particle spawn rate temporarily to guarantee particles for testing
    page.evaluate("clearInterval(window._particleInterval); window._particleInterval = setInterval(() => { for(let i=0; i<5; i++) spawnParticle(); }, 100);")

    # Let the simulation run for a bit to generate some particles
    time.sleep(3)

    # Check if particles exist
    particle_count = page.locator(".crystal-particle").count()
    print(f"Found {particle_count} active particles.")

    # Take a screenshot to visually verify particles
    page.screenshot(path="verification/verify_particles.png")

    time.sleep(1) # wait another second to catch any late errors
    if errors:
        print(f"Found {len(errors)} JavaScript errors:")
        for error in errors:
            print(f" - {error}")
    else:
        print("No JavaScript errors detected in the animation loop.")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
