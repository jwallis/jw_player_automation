"""Queue service (business layer).

Method names describe what a user does, not what the UI does - see
docs/standards/standards.md rule 2. Test scripts call into this, never into
LibraryPage/QueuePage directly.
"""

from __future__ import annotations

from pages.library_page import LibraryPage
from pages.queue_page import QueuePage
from exceptions.automation_errors import ValidationError

EMPTY_QUEUE_MESSAGE = "Tap and hold a song to add it to the queue"


class QueueService:
    def __init__(self, library_page: LibraryPage, queue_page: QueuePage):
        self.library_page = library_page
        self.queue_page = queue_page

    def queue_song(self, song_name: str) -> None:
        self.library_page.long_press_file(song_name)

    def open_queue(self) -> None:
        self.library_page.open_queue()

    def remove_queued_song(self, song_name: str) -> None:
        self.queue_page.long_press_queued_song(song_name)

    def open_queued_song(self, song_name: str) -> None:
        self.queue_page.click_queued_song(song_name)

    def validate_queued_song_present(self, song_name: str, parent_folder_name: str) -> None:
        expected_label = f"{song_name} ({parent_folder_name})"
        if not self.queue_page.is_queued_song_present(song_name):
            raise ValidationError(f"Expected queued song {expected_label!r} to be present, but it was not found")
        actual_label = self.queue_page.get_queued_song_label(song_name)
        if actual_label != expected_label:
            raise ValidationError(f"Expected queued song label {expected_label!r}, but got {actual_label!r}")

    def validate_queued_song_absent(self, song_name: str) -> None:
        if self.queue_page.is_queued_song_present(song_name):
            raise ValidationError(f"Expected queued song {song_name!r} to be absent, but it is still present")

    def validate_empty_queue_message_shown(self) -> None:
        actual = self.queue_page.get_empty_queue_message()
        if actual != EMPTY_QUEUE_MESSAGE:
            raise ValidationError(f"Expected empty-queue message {EMPTY_QUEUE_MESSAGE!r}, but got {actual!r}")
