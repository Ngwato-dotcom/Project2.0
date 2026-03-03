
from playwright.sync_api import Playwright, sync_playwright, expect



def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page.goto("https://demowebshop.tricentis.com/register")
    page.wait_for_load_state("networkidle")
    page.get_by_role("radio", name="Female").check()
    page.get_by_role("textbox", name="First name:").click()
    page.get_by_role("textbox", name="First name:").press("CapsLock")
    page.get_by_role("textbox", name="First name:").fill("N")
    page.get_by_role("textbox", name="First name:").press("CapsLock")
    page.get_by_role("textbox", name="First name:").fill("Nthabi")
    page.get_by_role("textbox", name="First name:").press("Tab")
    page.get_by_role("textbox", name="Last name:").press("CapsLock")
    page.get_by_role("textbox", name="Last name:").fill("B")
    page.get_by_role("textbox", name="Last name:").press("CapsLock")
    page.get_by_role("textbox", name="Last name:").fill("Book")
    page.get_by_role("textbox", name="Last name:").press("Tab")
    page.get_by_role("textbox", name="Email:").press("CapsLock")
    page.get_by_role("textbox", name="Email:").fill("N")
    page.get_by_role("textbox", name="Email:").press("CapsLock")
    page.get_by_role("textbox", name="Email:").fill("Nthabi@gmail.com")
    page.get_by_role("textbox", name="Email:").press("Tab")
    page.get_by_role("textbox", name="Password:", exact=True).fill("pass123")
    page.get_by_role("textbox", name="Password:", exact=True).press("Tab")
    page.get_by_role("textbox", name="Confirm password:").fill("pass")
    page.get_by_role("textbox", name="Confirm password:").click()
    page.get_by_role("textbox", name="Confirm password:").fill("pass123")
    page.get_by_role("button", name="Register").click()
    page.get_by_role("button", name="Continue").click()
    print("Yayi")


    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
