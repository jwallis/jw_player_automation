"""Queue screen page object.

Locators are the literal testTag values from QueueScreen.kt (JWP-49).
queued_song_<song name> carries the row's own display text ("<song title>
(<containing folder name>)") - the testTag sits on the inner Text, not the
outer Row, so reading .text off it returns the real rendered label directly,
same pattern as favorites_page.py/library_page.py.
"""

from __future__ import annotations

from pages.base_page import BasePage


class QueuePage(BasePage):
    BACK_BUTTON = "back_button"
    EMPTY_QUEUE_MESSAGE = "empty_queue_message"

    @staticmethod
    def queued_song_tag(song_name: str) -> str:
        return f"queued_song_{song_name}"

    def click_back(self) -> None:
        self.driver_wrapper.tap(self.BACK_BUTTON)

    def get_empty_queue_message(self) -> str:
        return self.driver_wrapper.find_by(self.EMPTY_QUEUE_MESSAGE).text

    def is_queued_song_present(self, song_name: str) -> bool:
        return self.driver_wrapper.is_present(self.queued_song_tag(song_name))

    def get_queued_song_label(self, song_name: str) -> str:
        return self.driver_wrapper.find_by(self.queued_song_tag(song_name)).text

    def long_press_queued_song(self, song_name: str, hold_seconds: float = 1.0) -> None:
        self.driver_wrapper.press_and_hold(self.queued_song_tag(song_name), hold_seconds)

    def click_queued_song(self, song_name: str) -> None:
        self.driver_wrapper.tap(self.queued_song_tag(song_name))
