"""Real Appium test scenarios for the "Favorites" epic - see
docs/qa/test_cases.md. One function per test case, built on the service
layer only (never raw driver/page calls) - see unittests/test_unit_tests.py's
own docstring for why these live apart from framework plumbing checks.

Fixture data (testdata/device_farm_extra_data.zip, granted as the root
folder) has no folder with more than one playable file except
genre_c/artist_a (song_a.mp3, song_b.mp3); genre_d and genre_e are both
completely empty folders directly under the root. Tests below pick fixture
folders accordingly rather than assuming the illustrative tree documented at
the top of test_cases.md (that tree isn't what's actually packed into the
zip today).
"""

from __future__ import annotations

from driver.driver_wrapper import DriverWrapper
from pages.favorites_page import FavoritesPage
from pages.library_page import LibraryPage
from pages.notification_permission_dialog_page import NotificationPermissionDialogPage
from pages.settings_page import SettingsPage
from services.favorites_service import FavoritesService
from services.library_service import LibraryService
from services.permissions_service import PermissionsService
from services.playback_service import PlaybackService
from services.settings_service import SettingsService

ROOT_FOLDER_PATH = "device_farm_extra_data"
ROOT_DISPLAY_NAME = "device_farm_extra_data"
EMPTY_FOLDER_A = "genre_d"
EMPTY_FOLDER_B = "genre_e"
MULTI_SONG_FOLDER = "artist_a"
MULTI_SONG_FOLDER_PARENT = "genre_c"
SECOND_SONG_PATH = "/genre_c/artist_a/song_b.mp3"
FIRST_SONG_PATH = "/genre_c/artist_a/song_a.mp3"


def _select_root_folder(driver_wrapper: DriverWrapper) -> LibraryPage:
    library_page = LibraryPage(driver_wrapper)
    library_page.open_settings()

    settings_page = SettingsPage(driver_wrapper)
    SettingsService(settings_page).set_root_folder(ROOT_FOLDER_PATH)
    settings_page.click_back()
    return library_page


def test_PLAYER_TC_054_long_pressing_folder_adds_favorite_without_duplicating(driver_wrapper: DriverWrapper):
    library_page = _select_root_folder(driver_wrapper)
    favorites_page = FavoritesPage(driver_wrapper)
    service = FavoritesService(library_page, favorites_page)

    service.favorite_folder(EMPTY_FOLDER_A)
    service.favorite_folder(EMPTY_FOLDER_A)
    service.open_favorites()

    service.validate_favorite_present(EMPTY_FOLDER_A, ROOT_DISPLAY_NAME)
    service.validate_favorite_count(EMPTY_FOLDER_A, 1)


def test_PLAYER_TC_056_favorites_icon_opens_favorites_list(driver_wrapper: DriverWrapper):
    library_page = _select_root_folder(driver_wrapper)
    favorites_page = FavoritesPage(driver_wrapper)
    service = FavoritesService(library_page, favorites_page)

    service.favorite_folder(EMPTY_FOLDER_A)
    service.open_favorites()

    service.validate_favorite_present(EMPTY_FOLDER_A, ROOT_DISPLAY_NAME)


def test_PLAYER_TC_064_favorites_icon_sits_close_to_settings_icon(driver_wrapper: DriverWrapper):
    library_page = LibraryPage(driver_wrapper)
    library_service = LibraryService(library_page)

    library_service.validate_favorites_icon_close_to_settings_icon()


def test_PLAYER_TC_057_empty_favorites_list_shows_placeholder_message(driver_wrapper: DriverWrapper):
    library_page = LibraryPage(driver_wrapper)
    favorites_page = FavoritesPage(driver_wrapper)
    service = FavoritesService(library_page, favorites_page)

    service.open_favorites()

    service.validate_empty_favorites_message_shown()


def test_PLAYER_TC_058_favorites_list_sorted_alphabetically_with_folder_and_parent_label(
    driver_wrapper: DriverWrapper,
):
    library_page = _select_root_folder(driver_wrapper)
    favorites_page = FavoritesPage(driver_wrapper)
    service = FavoritesService(library_page, favorites_page)

    service.favorite_folder(EMPTY_FOLDER_B)
    service.favorite_folder(EMPTY_FOLDER_A)
    service.open_favorites()

    service.validate_favorite_present(EMPTY_FOLDER_A, ROOT_DISPLAY_NAME)
    service.validate_favorite_present(EMPTY_FOLDER_B, ROOT_DISPLAY_NAME)
    service.validate_favorites_order([EMPTY_FOLDER_A, EMPTY_FOLDER_B])


def test_PLAYER_TC_060_tapping_favorite_with_songs_plays_first_song_and_clears_queue(
    driver_wrapper: DriverWrapper,
):
    permissions_page = NotificationPermissionDialogPage(driver_wrapper)
    PermissionsService(permissions_page).allow_notifications()

    library_page = _select_root_folder(driver_wrapper)
    library_service = LibraryService(library_page)
    playback_service = PlaybackService(library_page)
    favorites_page = FavoritesPage(driver_wrapper)
    favorites_service = FavoritesService(library_page, favorites_page)

    playback_service.play_song(SECOND_SONG_PATH)
    playback_service.wait_for_elapsed_time_to_advance()

    library_service.go_up_one_folder()
    favorites_service.favorite_folder(MULTI_SONG_FOLDER)
    favorites_service.open_favorites()
    favorites_service.select_favorite(MULTI_SONG_FOLDER)

    playback_service.validate_song_is_playing("song_a")
    playback_service.validate_elapsed_time_is_zero()

    playback_service.skip_song()
    playback_service.validate_song_is_playing("song_b")


def test_PLAYER_TC_061_tapping_favorite_with_no_songs_just_navigates(driver_wrapper: DriverWrapper):
    permissions_page = NotificationPermissionDialogPage(driver_wrapper)
    PermissionsService(permissions_page).allow_notifications()

    library_page = _select_root_folder(driver_wrapper)
    library_service = LibraryService(library_page)
    playback_service = PlaybackService(library_page)
    favorites_page = FavoritesPage(driver_wrapper)
    favorites_service = FavoritesService(library_page, favorites_page)

    playback_service.play_song(FIRST_SONG_PATH)
    playback_service.wait_for_elapsed_time_to_advance()
    elapsed_before = playback_service.get_elapsed_seconds()

    library_service.go_up_one_folder()
    library_service.go_up_one_folder()
    favorites_service.favorite_folder(EMPTY_FOLDER_A)
    favorites_service.open_favorites()
    favorites_service.select_favorite(EMPTY_FOLDER_A)

    playback_service.validate_song_is_playing("song_a")
    playback_service.validate_elapsed_time_at_least(elapsed_before)


def test_PLAYER_TC_062_long_pressing_favorite_removes_it(driver_wrapper: DriverWrapper):
    library_page = _select_root_folder(driver_wrapper)
    favorites_page = FavoritesPage(driver_wrapper)
    service = FavoritesService(library_page, favorites_page)

    service.favorite_folder(EMPTY_FOLDER_A)
    service.open_favorites()
    service.validate_favorite_present(EMPTY_FOLDER_A, ROOT_DISPLAY_NAME)

    service.remove_favorite(EMPTY_FOLDER_A)

    service.validate_favorite_absent(EMPTY_FOLDER_A)
    service.validate_empty_favorites_message_shown()
