import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime
import time

# Function to set up the Selenium Chrome driver
def setup_driver(headless=True):
    chrome_options = Options()
    if headless:
        chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    return driver

# Function to take a screenshot of a single webpage
def capture_screenshot(driver, url, output_dir="screenshots"):
    try:
        driver.get(url)
        time.sleep(2)  # Wait for the page to fully load

        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)

        # Generate a safe filename from URL
        filename = url.replace("https://", "").replace("http://", "").replace("/", "_")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_path = os.path.join(output_dir, f"{filename}_{timestamp}.png")

        driver.save_screenshot(screenshot_path)
        print(f"[✓] Screenshot saved: {screenshot_path}")
    except Exception as e:
        print(f"[✗] Failed to capture {url}: {e}")

# Main function to handle multiple URLs
def capture_multiple_screenshots(urls, headless=True):
    driver = setup_driver(headless=headless)
    for url in urls:
        capture_screenshot(driver, url)
    driver.quit()

# === Example Usage ===
if __name__ == "__main__":
    # Replace with your list of URLs
    urls_to_capture = [
        "https://example.com",
        "https://openai.com",
        "https://github.com"
    ]

    capture_multiple_screenshots(urls_to_capture, headless=True)
