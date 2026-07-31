import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://demoqa.com/checkbox")
    page.locator(".rc-tree-switcher").click()
    page.locator(".rc-tree-switcher.rc-tree-switcher_close").first.click()
    page.get_by_role("checkbox", name="Select Commands").click()
    page.locator(".rc-tree-switcher.rc-tree-switcher_close").first.click()
    page.locator(".rc-tree-switcher.rc-tree-switcher_close").first.click()
    page.get_by_role("checkbox", name="Select Angular").click()
    page.locator("div:nth-child(11) > .rc-tree-switcher").click()
    page.get_by_role("checkbox", name="Select Word File.doc").click()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
