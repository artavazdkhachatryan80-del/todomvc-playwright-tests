import pytest
from playwright.sync_api import expect
from pages.todo_page import TodoPage


# --------------------------------------------------------------------------- #
# Adding items                                                                 #
# --------------------------------------------------------------------------- #

class TestAddItem:
    def test_english_text(self, todo: TodoPage):
        todo.add("Buy milk")
        expect(todo.item("Buy milk")).to_be_visible()

    def test_non_english_characters(self, todo: TodoPage):
        # Cyrillic — makes sure the input handles Unicode properly
        todo.add("Купить молоко")
        expect(todo.item("Купить молоко")).to_be_visible()

    def test_item_with_numbers(self, todo: TodoPage):
        todo.add("Call 3 clients by 5pm")
        expect(todo.item("Call 3 clients by 5pm")).to_be_visible()


# --------------------------------------------------------------------------- #
# Completing items                                                             #
# --------------------------------------------------------------------------- #

class TestCompleteItem:
    def test_completed_item_shows_in_completed_view(self, todo: TodoPage):
        todo.add("Write release notes")
        todo.add("Deploy to staging")

        todo.complete("Write release notes")

        # item gets the css class right away
        expect(todo.item("Write release notes")).to_have_class("completed")

        # only the finished one survives the Completed filter
        todo.filter("Completed")
        expect(todo.visible_items).to_have_count(1)
        expect(todo.item("Write release notes")).to_be_visible()
        expect(todo.item("Deploy to staging")).not_to_be_visible()


# --------------------------------------------------------------------------- #
# Deleting items                                                               #
# --------------------------------------------------------------------------- #

class TestDeleteItem:
    def test_deleted_item_gone_from_all_views(self, todo: TodoPage):
        todo.add("Refactor login flow")
        todo.add("Fix flaky test")

        todo.delete("Refactor login flow")

        # gone from the default All view
        expect(todo.item("Refactor login flow")).to_have_count(0)
        expect(todo.item("Fix flaky test")).to_be_visible()

        # gone from Active too
        todo.filter("Active")
        expect(todo.item("Refactor login flow")).to_have_count(0)

        # and obviously from Completed
        todo.filter("Completed")
        expect(todo.item("Refactor login flow")).to_have_count(0)


# --------------------------------------------------------------------------- #
# Filters                                                                      #
# --------------------------------------------------------------------------- #

class TestFilters:
    def test_active_filter_hides_completed_items(self, todo: TodoPage):
        todo.add("Review design mockups")
        todo.add("Update changelog")

        todo.complete("Update changelog")
        todo.filter("Active")

        expect(todo.visible_items).to_have_count(1)
        expect(todo.item("Review design mockups")).to_be_visible()
        expect(todo.item("Update changelog")).not_to_be_visible()

    def test_completed_filter_hides_active_items(self, todo: TodoPage):
        todo.add("Write unit tests")
        todo.add("Merge PR #42")

        todo.complete("Merge PR #42")
        todo.filter("Completed")

        expect(todo.visible_items).to_have_count(1)
        expect(todo.item("Merge PR #42")).to_be_visible()
        expect(todo.item("Write unit tests")).not_to_be_visible()
