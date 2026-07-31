import re
import time
from playwright.sync_api import Page, expect, Playwright, sync_playwright

#def test_input2(page: Page):
def test_checkbox(playwright: Playwright) -> None:
    browser=playwright.chromium.launch(headless=False, slow_mo=1000)
    context=browser.new_context(record_video_dir="Videos/Checkbox")
    context=browser.new_context(
        viewport={'width':1500, 'height':800}
    )
    
    page=context.new_page()
    page.goto("https://demoqa.com/checkbox")
    expect(page).to_have_title("demosite")
    
    # Tiempo espera
    page.set_default_navigation_timeout(5000)
    
    che1=page.locator("//*[@id='root']/div/div/div/div[2]/div[1]/div/div[3]/div/div/div/div[1]/span[2]")
    expect(che1).to_be_visible()
    che1.click()
    
    che2=page.locator("//*[@id='root']/div/div/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/span[2]")
    expect(che2).to_be_visible()
    che2.click()
    
    
    che3=page.locator("//*[@id='root']/div/div/div/div[2]/div[1]/div/div[3]/div/div/div/div[4]/span[3]")
    expect(che3).to_be_visible()
    che3.click()
    
    context.close()
    page.close()
    
    