import pytest
from playwright.sync_api import Page
from pages.todo_page import TodoPage


@pytest.fixture
def todo(page: Page) -> TodoPage:
    p = TodoPage(page)
    p.open()
    return p
