"""Library browsing service (business layer)."""

from __future__ import annotations

from pages.library_page import LibraryPage
from exceptions.automation_errors import ValidationError

EMPTY_LIBRARY_MESSAGE = "Please choose a root folder "


class LibraryService:
    def __init__(self, library_page: LibraryPage):
        self.library_page = library_page

    def open_folder(self, folder_name: str) -> None:
        self.library_page.driver_wrapper.tap(LibraryPage.folder_tag(folder_name))

    def go_up_one_folder(self) -> None:
        self.library_page.driver_wrapper.tap(LibraryPage.BACK_ROW)

    def find_song(self, song_name: str) -> bool:
        return self.library_page.driver_wrapper.is_present(LibraryPage.file_tag(song_name))

    def validate_empty_library_message_shown(self) -> None:
        actual = self.library_page.get_empty_library_message()
        if actual != EMPTY_LIBRARY_MESSAGE:
            raise ValidationError(
                f"Expected empty-library message {EMPTY_LIBRARY_MESSAGE!r}, but got {actual!r}"
            )

    def validate_favorites_icon_close_to_settings_icon(self) -> None:
        """Validates the favorites icon sits close to the settings icon - the
        gap between them is smaller than the favorites icon's own width -
        rather than an absolute pixel threshold, so this holds regardless of
        device resolution/density."""
        gap = self.library_page.get_settings_icon_left_edge() - self.library_page.get_favorites_icon_right_edge()
        icon_width = self.library_page.get_favorites_icon_width()
        if gap >= icon_width:
            raise ValidationError(
                f"Expected favorites icon to sit close to the settings icon (gap < icon width "
                f"{icon_width}px), but the gap was {gap}px"
            )

    def validate_queue_icon_close_to_favorites_icon(self) -> None:
        """Validates the queue icon sits close to the favorites icon - the
        gap between them is smaller than the queue icon's own width - rather
        than an absolute pixel threshold, so this holds regardless of device
        resolution/density, same reasoning as validate_favorites_icon_close_
        to_settings_icon above."""
        gap = self.library_page.get_favorites_icon_left_edge() - self.library_page.get_queue_icon_right_edge()
        icon_width = self.library_page.get_queue_icon_width()
        if gap >= icon_width:
            raise ValidationError(
                f"Expected queue icon to sit close to the favorites icon (gap < icon width "
                f"{icon_width}px), but the gap was {gap}px"
            )

    def validate_current_folder_is(self, folder_name: str) -> None:
        actual = self.library_page.get_back_row_text()
        if actual != folder_name:
            raise ValidationError(f"Expected current folder header to read {folder_name!r}, but got {actual!r}")

    def validate_song_is_highlighted(self, song_name: str) -> None:
        if not self.library_page.is_file_highlighted(song_name):
            raise ValidationError(f"Expected {song_name!r} row to be highlighted, but it was not")

    def validate_song_is_not_highlighted(self, song_name: str) -> None:
        if self.library_page.is_file_highlighted(song_name):
            raise ValidationError(f"Expected {song_name!r} row not to be highlighted, but it was")
