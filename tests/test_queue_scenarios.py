"""Real Appium test scenarios for the "Queue" epic - see
docs/qa/test_cases.md. One function per test case, built on the service
layer only (never raw driver/page calls) - see unittests/test_unit_tests.py's
own docstring for why these live apart from framework plumbing checks.

Fixture data (testdata/device_farm_extra_data.zip, granted as the root
folder) has no folder with more than one playable file except
genre_c/artist_a (song_a.mp3, song_b.mp3) - see test_favorites_scenarios.py's
own docstring. Tests below pick fixture folders accordingly rather than
assuming the illustrative tree documented at the top of test_cases.md.
"""

from __future__ import annotations

from driver.driver_wrapper import DriverWrapper
from pages.library_page import LibraryPage
from pages.queue_page import QueuePage
from pages.settings_page import SettingsPage
from services.library_service import LibraryService
from services.queue_service import QueueService
from services.settings_service import SettingsService

ROOT_FOLDER_PATH = "device_farm_extra_data"
MULTI_SONG_FOLDER = "artist_a"
MULTI_SONG_FOLDER_PARENT = "genre_c"
FIRST_SONG_NAME = "song_a"
SECOND_SONG_NAME = "song_b"


def _select_root_folder(driver_wrapper: DriverWrapper) -> LibraryPage:
    library_page = LibraryPage(driver_wrapper)
    library_page.open_settings()

    settings_page = SettingsPage(driver_wrapper)
    SettingsService(settings_page).set_root_folder(ROOT_FOLDER_PATH)
    settings_page.click_back()
    return library_page


def test_PLAYER_TC_068_queue_icon_sits_close_to_favorites_icon(driver_wrapper: DriverWrapper):
    library_page = LibraryPage(driver_wrapper)
    library_service = LibraryService(library_page)

    library_service.validate_queue_icon_close_to_favorites_icon()


def test_PLAYER_TC_070_queue_icon_opens_queue_screen_showing_queued_song(driver_wrapper: DriverWrapper):
    library_page = _select_root_folder(driver_wrapper)
    library_page.driver_wrapper.tap(LibraryPage.folder_tag(MULTI_SONG_FOLDER_PARENT))
    library_page.driver_wrapper.tap(LibraryPage.folder_tag(MULTI_SONG_FOLDER))

    queue_page = QueuePage(driver_wrapper)
    service = QueueService(library_page, queue_page)

    service.queue_song(FIRST_SONG_NAME)
    service.open_queue()

    service.validate_queued_song_present(FIRST_SONG_NAME, MULTI_SONG_FOLDER)


def test_PLAYER_TC_071_empty_queue_list_shows_placeholder_message(driver_wrapper: DriverWrapper):
    library_page = LibraryPage(driver_wrapper)
    queue_page = QueuePage(driver_wrapper)
    service = QueueService(library_page, queue_page)

    service.open_queue()

    service.validate_empty_queue_message_shown()


def test_PLAYER_TC_073_long_pressing_queued_song_removes_it_from_list(driver_wrapper: DriverWrapper):
    library_page = _select_root_folder(driver_wrapper)
    library_page.driver_wrapper.tap(LibraryPage.folder_tag(MULTI_SONG_FOLDER_PARENT))
    library_page.driver_wrapper.tap(LibraryPage.folder_tag(MULTI_SONG_FOLDER))

    queue_page = QueuePage(driver_wrapper)
    service = QueueService(library_page, queue_page)

    service.queue_song(FIRST_SONG_NAME)
    service.queue_song(SECOND_SONG_NAME)
    service.open_queue()
    service.validate_queued_song_present(FIRST_SONG_NAME, MULTI_SONG_FOLDER)
    service.validate_queued_song_present(SECOND_SONG_NAME, MULTI_SONG_FOLDER)

    service.remove_queued_song(FIRST_SONG_NAME)

    service.validate_queued_song_absent(FIRST_SONG_NAME)
    service.validate_queued_song_present(SECOND_SONG_NAME, MULTI_SONG_FOLDER)


def test_PLAYER_TC_075_tapping_queued_song_navigates_to_its_folder_and_highlights_it(driver_wrapper: DriverWrapper):
    library_page = _select_root_folder(driver_wrapper)
    library_page.driver_wrapper.tap(LibraryPage.folder_tag(MULTI_SONG_FOLDER_PARENT))
    library_page.driver_wrapper.tap(LibraryPage.folder_tag(MULTI_SONG_FOLDER))

    queue_page = QueuePage(driver_wrapper)
    queue_service = QueueService(library_page, queue_page)
    library_service = LibraryService(library_page)

    queue_service.queue_song(SECOND_SONG_NAME)
    library_service.go_up_one_folder()
    library_service.go_up_one_folder()

    queue_service.open_queue()
    queue_service.open_queued_song(SECOND_SONG_NAME)

    library_service.validate_current_folder_is(MULTI_SONG_FOLDER)
    library_service.validate_song_is_highlighted(SECOND_SONG_NAME)
