"""Favorites service (business layer).

Method names describe what a user does, not what the UI does - see
docs/standards/standards.md rule 2. Test scripts call into this, never into
LibraryPage/FavoritesPage directly.
"""

from __future__ import annotations

from pages.favorites_page import FavoritesPage
from pages.library_page import LibraryPage
from exceptions.automation_errors import ValidationError

EMPTY_FAVORITES_MESSAGE = "Tap and hold a folder to add to favorites"


class FavoritesService:
    def __init__(self, library_page: LibraryPage, favorites_page: FavoritesPage):
        self.library_page = library_page
        self.favorites_page = favorites_page

    def favorite_folder(self, folder_name: str) -> None:
        self.library_page.long_press_folder(folder_name)

    def open_favorites(self) -> None:
        self.library_page.open_favorites()

    def select_favorite(self, folder_name: str) -> None:
        self.favorites_page.tap_favorite(folder_name)

    def remove_favorite(self, folder_name: str) -> None:
        self.favorites_page.long_press_favorite(folder_name)

    def validate_favorite_present(self, folder_name: str, parent_folder_name: str) -> None:
        expected_label = f"{folder_name} ({parent_folder_name})"
        if not self.favorites_page.is_favorite_present(folder_name):
            raise ValidationError(f"Expected favorite {expected_label!r} to be present, but it was not found")
        actual_label = self.favorites_page.get_favorite_label(folder_name)
        if actual_label != expected_label:
            raise ValidationError(f"Expected favorite label {expected_label!r}, but got {actual_label!r}")

    def validate_favorite_absent(self, folder_name: str) -> None:
        if self.favorites_page.is_favorite_present(folder_name):
            raise ValidationError(f"Expected favorite {folder_name!r} to be absent, but it is still present")

    def validate_favorite_count(self, folder_name: str, expected_count: int) -> None:
        actual_count = self.favorites_page.get_favorite_count(folder_name)
        if actual_count != expected_count:
            raise ValidationError(
                f"Expected {expected_count} favorite entries for {folder_name!r}, but found {actual_count}"
            )

    def validate_empty_favorites_message_shown(self) -> None:
        actual = self.favorites_page.get_empty_favorites_message()
        if actual != EMPTY_FAVORITES_MESSAGE:
            raise ValidationError(
                f"Expected empty-favorites message {EMPTY_FAVORITES_MESSAGE!r}, but got {actual!r}"
            )

    def validate_favorites_order(self, expected_order: list[str]) -> None:
        """Validates that the favorite rows named in expected_order appear in
        that exact top-to-bottom sequence, by comparing each row's own
        on-screen vertical position (there's no API-level ordering to
        inspect - the rendered position is the only observable proof of
        sort order)."""
        positions = [(name, self.favorites_page.get_favorite_vertical_position(name)) for name in expected_order]
        actual_order = [name for name, _ in sorted(positions, key=lambda entry: entry[1])]
        if actual_order != expected_order:
            raise ValidationError(f"Expected favorites in order {expected_order}, but got {actual_order}")
