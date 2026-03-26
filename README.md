<<<<<<< HEAD
# todomvc-playwright

E2E tests for [TodoMVC](https://demo.playwright.dev/todomvc/#/) — Python + Playwright.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install pytest pytest-playwright
playwright install chromium
```

## Run

```bash
pytest                        # all tests, headless
pytest --headed               # watch the browser
pytest -k TestFilters         # one class only
pytest -v                     # verbose
```

## Structure

```
├── pages/
│   └── todo_page.py    # Page Object
├── tests/
│   └── test_todomvc.py # test cases
├── conftest.py         # shared fixtures
└── pytest.ini
```

## What's covered

- Add item — English text
- Add item — non-English (Cyrillic) characters
- Add item — text containing numbers
- Complete item → appears in Completed view, gets `completed` class
- Delete item → gone from All / Active / Completed views
- Active filter → shows only incomplete items
- Completed filter → shows only completed items
=======
# todomvc-playwright-tests
>>>>>>> f2b48303fb3559787feff41681b68e34d97a7d62
