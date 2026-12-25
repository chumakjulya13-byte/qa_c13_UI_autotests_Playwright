import os
import pytest
from playwright.sync_api import sync_playwright, Page

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.firefox.launch()
        yield browser
        browser.close()

@pytest.fixture
def page(browser, request):
    page = browser.new_page()

    yield page

    if request.node.rep_call.failed:
        os.makedirs("screenshot", exist_ok=True)
        page.screenshot(path=f"screenshot/{request.node.name}.png")

    page.close()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
