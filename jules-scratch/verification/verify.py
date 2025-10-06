from playwright.sync_api import sync_playwright
import os

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()

    # Get the absolute path to index.html
    current_dir = os.getcwd()
    file_path = os.path.join(current_dir, "index.html")

    page.goto(f"file://{file_path}")

    # Add a task
    page.fill("#taskInput", "My new task")
    page.click("button:has-text('Add Task')")

    # Take screenshot
    page.screenshot(path="jules-scratch/verification/verification.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)