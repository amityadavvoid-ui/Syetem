from playwright.sync_api import Page, expect, sync_playwright

def verify_feature(page: Page):
  page.goto("http://localhost:8080")
  page.wait_for_timeout(500)

  # Wait for UI to load
  page.wait_for_selector("#levelCenter")

  # Trigger particles by setting a high tier (level 150)
  page.evaluate("player.level = 150; updateUI();")
  page.wait_for_timeout(2000) # Wait to see particles and ensure rAF loop is running smoothly

  page.screenshot(path="verification/verification.png")
  page.wait_for_timeout(1000)

if __name__ == "__main__":
  with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(record_video_dir="verification/video")
    page = context.new_page()
    try:
      verify_feature(page)
    finally:
      context.close()
      browser.close()
