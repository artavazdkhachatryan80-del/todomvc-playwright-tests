from playwright.sync_api import Page, Locator


URL = "https://demo.playwright.dev/todomvc/#/"


class TodoPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self._input: Locator = page.get_by_placeholder("What needs to be done?")
        self._items: Locator = page.locator(".todo-list li")

    def open(self) -> None:
        self.page.goto(URL)

    def add(self, text: str) -> None:
        self._input.fill(text)
        self._input.press("Enter")

    def complete(self, text: str) -> None:
        self._item(text).locator(".toggle").check()

    def delete(self, text: str) -> None:
        row = self._item(text)
        row.hover()
        row.locator(".destroy").click()

    def filter(self, name: str) -> None:
        self.page.get_by_role("link", name=name).click()

    def item(self, text: str) -> Locator:
        return self._item(text)

    @property
    def visible_items(self) -> Locator:
        return self._items

    def _item(self, text: str) -> Locator:
        return self._items.filter(has_text=text)
