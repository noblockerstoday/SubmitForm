import time
from playwright.sync_api import Page, expect


def test_complete_sign_in_form(page : Page):
    page.goto("https://letcode.in/forms")
    page.locator("#firstname").fill("Test")
    page.locator("#lasttname").fill("User")
    page.locator("#email").fill("testuser@gmail.com")
    page.locator("form div").filter(has_text="EmailCountry codeUSA (+1)UK").get_by_role("combobox").select_option("44")
    page.get_by_placeholder("Phone Number").fill("0123456789")
    page.get_by_placeholder("Address Line-1").fill("Home")
    page.get_by_placeholder("Address Line-2").fill("Address")
    page.locator("#state").fill("London")
    page.locator("#postalcode").fill("ABC123")
    page.locator("form div").filter(has_text="Postal-CodeCountryAfghanistan").get_by_role("combobox").select_option("United Kingdom")
    page.locator("#Date").type("13/11/2025")
    page.locator("#Date").clear()
    page.locator("#male").click()
    page.get_by_label("I agree to the terms and conditions").check()
    page.get_by_role("button", name="Submit").hover()
