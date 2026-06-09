from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    reg_url = "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration"
    dash_url = "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/dashboard"

    page.goto(reg_url)
    page.locator("[data-testid='registration-form-email-input'] input").fill("user@example.com")
    page.locator("[data-testid='registration-form-username-input'] input").fill("testuser")
    page.locator("[data-testid='registration-form-password-input'] input").fill("password123")
    page.locator("[data-testid='registration-page-registration-button']").click()

    dashboard_title = page.locator("[data-testid='dashboard-toolbar-title-text']")
    expect(page).to_have_url(dash_url)
    expect(dashboard_title).to_be_visible()
    expect(dashboard_title).to_have_text("Dashboard")

    ##input("WAITING FOR INPUT...")

    browser.close()
