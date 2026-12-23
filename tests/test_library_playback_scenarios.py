"""Real Appium test scenarios for the "Library Playback" epic - see
docs/qa/test_cases.md. One function per test case, built on the service
layer only (never raw driver/page calls) - see unittests/test_unit_tests.py's
own docstring for why these live apart from framework plumbing checks.
"""

from __future__ import annotations

from driver.driver_wrapper import DriverWrapper
from pages.library_page import LibraryPage
from pages.notification_permission_dialog_page import NotificationPermissionDialogPage
from pages.settings_page import SettingsPage
from services.library_service import LibraryService
from services.permissions_service import PermissionsService
from services.playback_service import PlaybackService
from services.settings_service import SettingsService

ROOT_FOLDER_PATH = "device_farm_extra_data"
# song_a is ~75s and song_b ~35s (testdata/device_farm_extra_data.zip), so a
# seek computed from the first track's duration lands nowhere near the
# second track's midpoint.
FIRST_SONG_PATH = "/genre_c/artist_a/song_a.mp3"
SECOND_SONG_NAME = "song_b.mp3"
SECOND_SONG_MIDPOINT_SECONDS = 18
MIDPOINT_TOLERANCE_SECONDS = 4
FIRST_SONG_DURATION_SECONDS = 75
DURATION_TOLERANCE_SECONDS = 10
ARTIST_FOLDER = "artist_a"
SECOND_SONG_PATH = "/genre_c/artist_a/song_b.mp3"
FIRST_SONG_NAME = "song_a"
SECOND_SONG_FILE_NAME = "song_b"


def test_PLAYER_TC_050_seek_bar_uses_currently_playing_tracks_duration(driver_wrapper: DriverWrapper):
    permissions_page = NotificationPermissionDialogPage(driver_wrapper)
    PermissionsService(permissions_page).allow_notifications()

    library_page = LibraryPage(driver_wrapper)
    library_page.open_settings()

    settings_page = SettingsPage(driver_wrapper)
    SettingsService(settings_page).set_root_folder(ROOT_FOLDER_PATH)
    settings_page.click_back()

    service = PlaybackService(library_page)
    service.play_song(FIRST_SONG_PATH)
    service.wait_for_elapsed_time_to_advance()

    service.play_song(SECOND_SONG_NAME)
    service.wait_for_elapsed_time_to_advance()

    service.seek_to_fraction(0.5)
    service.validate_elapsed_time_within(SECOND_SONG_MIDPOINT_SECONDS, tolerance_seconds=MIDPOINT_TOLERANCE_SECONDS)


def test_PLAYER_TC_052_mini_player_shows_total_time_next_to_elapsed_time(driver_wrapper: DriverWrapper):
    permissions_page = NotificationPermissionDialogPage(driver_wrapper)
    PermissionsService(permissions_page).allow_notifications()

    library_page = LibraryPage(driver_wrapper)
    library_page.open_settings()

    settings_page = SettingsPage(driver_wrapper)
    SettingsService(settings_page).set_root_folder(ROOT_FOLDER_PATH)
    settings_page.click_back()

    service = PlaybackService(library_page)
    service.play_song(FIRST_SONG_PATH)
    service.wait_for_elapsed_time_to_advance()

    service.validate_total_duration_within(FIRST_SONG_DURATION_SECONDS, tolerance_seconds=DURATION_TOLERANCE_SECONDS)


def test_PLAYER_TC_074_tapping_mini_player_title_navigates_to_track_folder_and_highlights_it(
    driver_wrapper: DriverWrapper,
):
    permissions_page = NotificationPermissionDialogPage(driver_wrapper)
    PermissionsService(permissions_page).allow_notifications()

    library_page = LibraryPage(driver_wrapper)
    library_page.open_settings()

    settings_page = SettingsPage(driver_wrapper)
    SettingsService(settings_page).set_root_folder(ROOT_FOLDER_PATH)
    settings_page.click_back()

    library_service = LibraryService(library_page)
    playback_service = PlaybackService(library_page)

    playback_service.play_song(SECOND_SONG_PATH)
    playback_service.wait_for_elapsed_time_to_advance()

    library_service.go_up_one_folder()
    library_service.go_up_one_folder()

    playback_service.jump_to_current_track_folder()

    library_service.validate_current_folder_is(ARTIST_FOLDER)
    library_service.validate_song_is_highlighted(SECOND_SONG_FILE_NAME)

    playback_service.play_song(FIRST_SONG_NAME)

    playback_service.validate_song_is_playing(FIRST_SONG_NAME)
    library_service.validate_song_is_highlighted(FIRST_SONG_NAME)
    library_service.validate_song_is_not_highlighted(SECOND_SONG_FILE_NAME)
