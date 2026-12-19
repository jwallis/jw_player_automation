"""Favorites list screen page object.

Locators are the literal testTag values from FavoritesScreen.kt (JWP-46).
favorite_<folder name> carries the row's own display text ("<folder name>
(<parent folder name>)") - the testTag sits on the inner Text, not the outer
Row, so reading .text off it returns the real rendered label directly, same
pattern as library_page.py/settings_page.py.
"""

from __future__ import annotations

from pages.base_page import BasePage


class FavoritesPage(BasePage):
    BACK_BUTTON = "back_button"
    EMPTY_FAVORITES_MESSAGE = "empty_favorites_message"

    @staticmethod
    def favorite_tag(folder_name: str) -> str:
        return f"favorite_{folder_name}"

    def click_back(self) -> None:
        self.driver_wrapper.tap(self.BACK_BUTTON)

    def get_empty_favorites_message(self) -> str:
        return self.driver_wrapper.find_by(self.EMPTY_FAVORITES_MESSAGE).text

    def is_favorite_present(self, folder_name: str) -> bool:
        return self.driver_wrapper.is_present(self.favorite_tag(folder_name))

    def get_favorite_count(self, folder_name: str) -> int:
        return self.driver_wrapper.count_present(self.favorite_tag(folder_name))

    def get_favorite_label(self, folder_name: str) -> str:
        return self.driver_wrapper.find_by(self.favorite_tag(folder_name)).text

    def get_favorite_vertical_position(self, folder_name: str) -> int:
        return self.driver_wrapper.find_by(self.favorite_tag(folder_name)).location["y"]

    def tap_favorite(self, folder_name: str) -> None:
        self.driver_wrapper.tap(self.favorite_tag(folder_name))

    def long_press_favorite(self, folder_name: str, hold_seconds: float = 1.0) -> None:
        self.driver_wrapper.press_and_hold(self.favorite_tag(folder_name), hold_seconds)
