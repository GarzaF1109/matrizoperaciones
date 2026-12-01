from playwright.sync_api import Page


def test_example(page: Page) -> None:
    page.goto("http://localhost:8001/")
