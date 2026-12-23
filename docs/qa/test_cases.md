# JW Player - Test Cases

Lives in `jw_player_automation` (not `jw_player`) - this repo owns the whole
QA layer: test cases here, automation scripts alongside them. Maps to
[user_stories.md](https://github.com/jwallis/jw_player/blob/main/docs/qa/user_stories.md)
in `jw_player` (PLAYER-001 .. PLAYER-025) - that file is a frozen retroactive
backlog and stays there, it isn't part of this repo's ongoing automation.
IDs are sequential across the whole file: PLAYER_TC-001+.
"Automatable (Appium)" reflects practical UI-automation feasibility, not
theoretical possibility (e.g. system file-picker dialogs and internal
player-volume/timing state are marked No even though Appium can technically
reach across apps, because they are flaky/opaque in practice).
"Jira Issue ID" is the Jira key of the user story that caused this test case to
be written.

## Test Data / Fixture Setup

Unless a test case says otherwise, assume this folder tree exists under a
root folder that has already been granted to the app:

```
Root/
  FolderA/
    FolderA1/                 (contains 2 playable audio files)
    track_a1.mp3               (~10s)
    track_a2.mp3               (~10s)
  .hidden_folder/               (name starts with ".")
  .hidden_track.mp3             (name starts with ".")
  mixed_ext/
    song.mp3
    song.m4a
    song.wav
    song.flac                   (unsupported extension)
    notes.txt                   (unsupported extension)
  many_items/                   (30+ folders/files - more than one screen)
  seek_test.mp3                 (exactly 60s duration, no ID3 artist tag)
  Long Track With A Really Long Title And Artist Name.mp3
                                 (~90s, has an ID3 artist tag; title+artist
                                  combined text is wider than the screen)

white_noise_sample.mp3           (short file, ~5s, picked separately via
                                  the white-noise file picker, does not
                                  need to live under Root/)
```

TC IDs below reference files from this tree by name.

## Epic: Library Browsing & Navigation

---
### PLAYER_TC-001: Selecting a root folder persists it and updates the button label
**Story:** PLAYER-001
**Jira Issue ID:** JWP-4
**Priority:** High
**Automatable (Appium):** No (system folder picker / DocumentsUI is out of app control)
**Test Data:** Root/ folder from fixture setup
**Steps:**
 1. Open Settings, note the "Root Folder" button reads "Select Folder".
 2. Tap the button, pick Root/ in the system folder picker.
 3. Confirm the button now reads "Root".
 4. Force-stop and relaunch the app, reopen Settings.
    Expected: Button still reads "Root" (selection survived restart) and
    the main screen browses Root/'s contents.
---
### PLAYER_TC-002: Main screen prompts for a root folder when none is set
**Story:** PLAYER-001
**Jira Issue ID:** JWP-4
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Fresh app install / cleared app data (no root folder chosen)
**Steps:**
 1. Launch the app on a fresh install, past the splash screen.
    Expected: Main screen shows the text "set the root folder" instead of
    a file/folder list.
---
### PLAYER_TC-003: Folder contents are listed sorted, folders before files, with correct icons
**Story:** PLAYER-002
**Jira Issue ID:** JWP-5
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/ (contains FolderA, mixed_ext, many_items as folders; seek_test.mp3,
           "Long Track..." as files)
**Steps:**
 1. Navigate to Root/.
 2. Read the row order and each row's icon.
    Expected: All folders appear first (alphabetical, case-insensitive),
    followed by all playable files (alphabetical); folder rows show a
    folder icon, file rows show a music-note icon.
---
### PLAYER_TC-004: Hidden files and folders (leading ".") are excluded from the listing
**Story:** PLAYER-002
**Jira Issue ID:** JWP-5
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Root/ containing .hidden_folder and .hidden_track.mp3
**Steps:**
 1. Navigate to Root/.
    Expected: Neither ".hidden_folder" nor ".hidden_track.mp3" appears
    anywhere in the list.
---
### PLAYER_TC-005: Only supported audio extensions (mp3, m4a, wav) are listed as files
**Story:** PLAYER-002
**Jira Issue ID:** JWP-5
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** mixed_ext/ (song.mp3, song.m4a, song.wav, song.flac, notes.txt)
**Steps:**
 1. Navigate to Root/mixed_ext/.
    Expected: song.mp3, song.m4a and song.wav are listed; song.flac and
    notes.txt are not listed anywhere.
---
### PLAYER_TC-006: Tapping a folder opens it and shows its contents
**Story:** PLAYER-003
**Jira Issue ID:** JWP-6
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/FolderA/ (contains FolderA1, track_a1.mp3, track_a2.mp3)
**Steps:**
 1. Navigate to Root/.
 2. Tap "FolderA".
    Expected: Screen now shows FolderA's contents (FolderA1, track_a1.mp3,
    track_a2.mp3) and the pinned header reads "FolderA".
---
### PLAYER_TC-007: System back button navigates up one level from a subfolder
**Story:** PLAYER-004
**Jira Issue ID:** JWP-7
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/FolderA/FolderA1/
**Steps:**
 1. Navigate to Root/FolderA/FolderA1/.
 2. Press the system back button.
    Expected: Screen shows Root/FolderA/'s contents (one level up), app
    remains in the foreground.
---
### PLAYER_TC-008: System back button backgrounds the app when at the root folder
**Story:** PLAYER-005
**Jira Issue ID:** JWP-8
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/ (already selected as root folder)
**Steps:**
 1. Navigate to Root/ (the root folder itself, not a subfolder).
 2. Press the system back button.
    Expected: App moves to the background (device shows the previous
    app/home screen); app process is not killed (re-opening it returns to
    Root/, not the splash screen).
---
### PLAYER_TC-009: Subfolder name stays pinned at the top while its contents scroll, and tapping it navigates up
**Story:** PLAYER-006
**Jira Issue ID:** JWP-9
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** many_items/ (30+ entries, overflows one screen)
**Steps:**
 1. Navigate to Root/many_items/.
    Expected: Header reads "many_items" at the very top of the screen.
 2. Scroll the list down through its contents.
    Expected: The "many_items" header remains fixed at the top and does
    not scroll away; only the folder/file rows beneath it scroll.
 3. Tap the pinned "many_items" header.
    Expected: Screen navigates up to Root/.
---
### PLAYER_TC-010: Scroll-edge arrows appear/disappear correctly as the list is scrolled
**Story:** PLAYER-007
**Jira Issue ID:** JWP-10
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** many_items/ (30+ entries, overflows one screen)
**Steps:**
 1. Navigate to Root/many_items/ and observe the top of the list.
    Expected: No up arrow is shown (already at the top); a static down
    arrow is shown in place of the bottom visible row (more content below).
 2. Scroll down partway (not to the end).
    Expected: A static up arrow now replaces the top visible row; the
    down arrow is still shown at the bottom.
 3. Continue scrolling to the very bottom of the list.
    Expected: The down arrow is gone and the true last item is visible;
    the up arrow is still shown at the top.
 4. Scroll back to the very top.
    Expected: The up arrow is gone and the true first item is visible
    again; the down arrow re-appears at the bottom.
---
### PLAYER_TC-011: The currently playing file is highlighted in its folder's list
**Story:** PLAYER-008
**Jira Issue ID:** JWP-11
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Root/seek_test.mp3
**Steps:**
 1. Navigate to Root/ and tap seek_test.mp3 to start playback.
 2. While it is playing, remain on / return to Root/'s listing.
    Expected: The seek_test.mp3 row shows inverted/highlighted colors
    (background and text swapped) compared to other rows.
---
### PLAYER_TC-012: Revisiting a folder within the same session does not re-read it from disk
**Story:** PLAYER-009
**Jira Issue ID:** JWP-12
**Priority:** Medium
**Automatable (Appium):** No (cache-hit vs. disk-read is an internal timing/
                       implementation detail not exposed to UI automation)
**Test Data:** Root/FolderA/ (containing several subfolders/files)
**Steps:**
 1. Navigate to Root/FolderA/ and note the time until its contents render.
 2. Navigate into FolderA/FolderA1/, then press back to return to FolderA/.
    Expected: FolderA/'s contents render immediately (no visible loading
    delay or flicker) on the second visit, and the listing is identical
    to step 1.
---
### PLAYER_TC-013: Drilling into a subfolder that was visible on screen loads instantly
**Story:** PLAYER-010
**Jira Issue ID:** JWP-13
**Priority:** Medium
**Automatable (Appium):** No (background-prefetch timing is an internal
                       implementation detail, not directly observable via UI)
**Test Data:** Root/FolderA/ (containing FolderA1)
**Steps:**
 1. Navigate to Root/FolderA/ and wait briefly (~1s) for the background
    prefetch of its subfolders to complete.
 2. Tap "FolderA1".
    Expected: FolderA1's contents render with no visible loading delay.
---
### PLAYER_TC-043: Empty-library placeholder text is friendly and specific
**Story:** JWP-29
**Jira Issue ID:** JWP-29
**Priority:** Low
**Automatable (Appium):** Yes
**Test Data:** Fresh app install / cleared app data (no root folder chosen)
**Steps:**
 1. Launch the app on a fresh install, past the splash screen.
    Expected: Main screen shows the placeholder text "No music yet — choose
    a folder to get started!" (replacing the old "set the root folder"
    text from PLAYER_TC-002).
---
### PLAYER_TC-044: Empty-library placeholder text says "Please" before the folder prompt
**Story:** JWP-30
**Jira Issue ID:** JWP-30
**Priority:** Low
**Automatable (Appium):** Yes
**Test Data:** Fresh app install / cleared app data (no root folder chosen)
**Steps:**
 1. Launch the app on a fresh install, past the splash screen.
    Expected: Main screen shows the placeholder text "No music yet. Please
    choose a folder to get started!" (replacing the "No music yet — choose
    a folder to get started!" text from PLAYER_TC-043).
---
### PLAYER_TC-051: Empty-library placeholder text reads "Please choose a root folder"
**Story:** JWP-42
**Jira Issue ID:** JWP-42
**Priority:** Low
**Automatable (Appium):** Yes
**Test Data:** Fresh app install / cleared app data (no root folder chosen)
**Steps:**
 1. Launch the app on a fresh install, past the splash screen.
    Expected: Main screen shows the placeholder text "Please choose a root
    folder " (note the trailing space; replacing the "Choose a root folder
    to get started!" text previously shown).

## Epic: Library Playback

---
### PLAYER_TC-014: Tapping a file starts playback and queues its sibling files
**Story:** PLAYER-011
**Jira Issue ID:** JWP-14
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/FolderA/ (track_a1.mp3, track_a2.mp3)
**Steps:**
 1. Navigate to Root/FolderA/ and tap track_a1.mp3.
    Expected: Mini player shows track_a1 as the current track and starts
    playing (play/pause button shows the "pause" icon).
 2. Tap the "next" skip button.
    Expected: Playback advances to track_a2.mp3 (the other sibling file
    in the same folder), confirming both files were queued together.
---
### PLAYER_TC-015: Play/pause button toggles playback and preserves position on resume
**Story:** PLAYER-012
**Jira Issue ID:** JWP-15
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/seek_test.mp3 (60s duration)
**Steps:**
 1. Play seek_test.mp3, let it play for ~10 seconds.
 2. Tap play/pause.
    Expected: Playback pauses; icon switches to "play"; elapsed time
    stops advancing at roughly 0:10.
 3. Tap play/pause again.
    Expected: Playback resumes from ~0:10 (not restarted from 0:00); icon
    switches back to "pause".
---
### PLAYER_TC-016: Mini player shows the current track's title and artist
**Story:** PLAYER-013
**Jira Issue ID:** JWP-16
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** "Long Track With A Really Long Title And Artist Name.mp3" (has
           an ID3 artist tag); Root/seek_test.mp3 (no artist tag)
**Steps:**
 1. Play seek_test.mp3.
    Expected: Mini player shows just the title text (no " - " separator),
    since there is no artist metadata.
 2. Play "Long Track With A Really Long Title And Artist Name.mp3".
    Expected: Mini player shows "<Artist> - <Title>" on a single line.
---
### PLAYER_TC-017: Title/artist text that overflows the screen width scrolls (marquee)
**Story:** PLAYER-013
**Jira Issue ID:** JWP-16
**Priority:** Low
**Automatable (Appium):** No (verifying an animated scroll position needs
                       visual/frame comparison beyond standard element
                       assertions)
**Test Data:** "Long Track With A Really Long Title And Artist Name.mp3"
**Steps:**
 1. Play the long-titled track.
 2. Observe the title/artist line for several seconds.
    Expected: The text scrolls horizontally (marquee) since it is wider
    than the screen; a short title (e.g. seek_test.mp3) does not scroll.
---
### PLAYER_TC-018: Elapsed time displays as MM:SS and updates during playback
**Story:** PLAYER-014
**Jira Issue ID:** JWP-17
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/seek_test.mp3 (60s duration)
**Steps:**
 1. Play seek_test.mp3 and read the elapsed time immediately.
    Expected: Text reads "00:00" (or close to it), centered above the
    seek bar.
 2. Wait 5 seconds and read the elapsed time again.
    Expected: Text now reads approximately "00:05" and continues to
    advance while playing.
---
### PLAYER_TC-019: Tapping a point on the seek bar jumps playback to that position
**Story:** PLAYER-015
**Jira Issue ID:** JWP-18
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/seek_test.mp3 (60s duration, so the bar's midpoint = ~30s)
**Steps:**
 1. Play seek_test.mp3.
 2. Tap the horizontal midpoint of the seek bar.
    Expected: Elapsed time jumps to approximately "00:30" and playback
    continues from there.
---
### PLAYER_TC-020: Dragging the seek bar thumb scrubs and commits the position on release
**Story:** PLAYER-016
**Jira Issue ID:** JWP-19
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/seek_test.mp3 (60s duration)
**Steps:**
 1. Play seek_test.mp3.
 2. Press down near the start of the seek bar and drag to roughly 75% of
    its width, then release.
    Expected: Elapsed time updates live while dragging, and on release
    settles at approximately "00:45" with playback continuing from there.
---
### PLAYER_TC-021: "Previous" button jumps to the previous track when within the first 3 seconds
**Story:** PLAYER-017
**Jira Issue ID:** JWP-20
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/FolderA/ (track_a1.mp3, track_a2.mp3)
**Steps:**
 1. Play track_a1.mp3, then tap "next" to move to track_a2.mp3.
 2. Within 3 seconds of track_a2.mp3 starting, tap the "previous" button.
    Expected: Playback switches to track_a1.mp3 (the previous track in
    the queue), starting from 0:00.
---
### PLAYER_TC-022: "Previous" button restarts the current track when more than 3 seconds have elapsed
**Story:** PLAYER-017
**Jira Issue ID:** JWP-20
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/seek_test.mp3 (60s duration)
**Steps:**
 1. Play seek_test.mp3 and let it play for at least 5 seconds.
 2. Tap the "previous" button.
    Expected: seek_test.mp3 restarts from 0:00 (elapsed time resets),
    same track continues playing rather than moving to a different file.
---
### PLAYER_TC-023: "Next" button on the last track in the queue wraps to the first track
**Story:** PLAYER-017
**Jira Issue ID:** JWP-20
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Root/FolderA/ (track_a1.mp3, track_a2.mp3 - 2-file queue)
**Steps:**
 1. Play track_a1.mp3, tap "next" once to reach track_a2.mp3 (the last
    track in the queue).
 2. Tap "next" again.
    Expected: Playback wraps around to track_a1.mp3 (the first track),
    rather than stopping.
---
### PLAYER_TC-024: Holding the rewind button seeks backward and stops cleanly at the start
**Story:** PLAYER-018
**Jira Issue ID:** JWP-21
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Root/seek_test.mp3 (60s duration)
**Steps:**
 1. Play seek_test.mp3 and let it reach roughly 0:05.
 2. Press and hold the rewind button until elapsed time reaches 0:00.
 3. Release the button.
    Expected: Playback stops seeking at exactly 0:00 (does not go
    negative/error), and resumes normal playback from 0:00.
---
### PLAYER_TC-025: Holding the fast-forward button to the end of a track advances to the next track
**Story:** PLAYER-018
**Jira Issue ID:** JWP-21
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Root/FolderA/ (track_a1.mp3 ~10s, track_a2.mp3)
**Steps:**
 1. Play track_a1.mp3.
 2. Press and hold the fast-forward button until it reaches the end of
    track_a1.mp3.
    Expected: Playback automatically advances to track_a2.mp3 and
    continues playing (does not stay stuck at the end of track_a1).
---
### PLAYER_TC-026: Releasing a hold-seek gesture mid-track resumes playback from the reached position
**Story:** PLAYER-018
**Jira Issue ID:** JWP-21
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Root/seek_test.mp3 (60s duration)
**Steps:**
 1. Play seek_test.mp3 from 0:00.
 2. Press and hold the fast-forward button for ~2 seconds (well short of
    the track's end), then release.
    Expected: Elapsed time is now well ahead of where playback started
    (seek advanced faster than real time), and playback resumes normally
    (audible/playing) from that new position, not paused or muted.
---
### PLAYER_TC-027: Track auto-advances to the next queued track when it finishes naturally
**Story:** PLAYER-019
**Jira Issue ID:** JWP-22
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/FolderA/ (track_a1.mp3 ~10s, track_a2.mp3)
**Steps:**
 1. Play track_a1.mp3 and let it play to completion without interacting
    with any controls.
    Expected: When track_a1.mp3 ends, track_a2.mp3 begins playing
    automatically without user action.
---
### PLAYER_TC-028: Playback stops (without wrapping) when the last track finishes naturally
**Story:** PLAYER-019
**Jira Issue ID:** JWP-22
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Root/FolderA/ (track_a1.mp3, track_a2.mp3 - 2-file queue)
**Steps:**
 1. Play track_a1.mp3, tap "next" to reach track_a2.mp3 (last in queue).
 2. Let track_a2.mp3 play to completion without interacting with controls.
    Expected: Playback stops after track_a2.mp3 ends; it does NOT wrap
    back around to play track_a1.mp3 automatically.
---
### PLAYER_TC-045: System media notification shows the current track's title and artist
**Story:** JWP-39
**Jira Issue ID:** JWP-39
**Priority:** Medium
**Automatable (Appium):** No (system notification panel is external Android
                       System UI, not the app's own Compose tree - its
                       layout/resource-ids are OEM- and version-dependent
                       and flaky/opaque to automate in practice, same
                       reasoning as the system file picker dialogs above)
**Test Data:** "Long Track With A Really Long Title And Artist Name.mp3"
           (has an ID3 artist tag); Root/FolderA/ (track_a1.mp3, track_a2.mp3)
**Steps:**
 1. Play "Long Track With A Really Long Title And Artist Name.mp3", then
    pull down the system notification shade.
    Expected: The media playback notification shows the track's actual
    title and artist, not blank.
 2. Tap "next" (or skip via a connected Bluetooth headset's controls) to
    move to another track, then pull down the notification shade again.
    Expected: The notification updates to show the new track's title and
    artist.
 3. With a paired Bluetooth headset or car head unit that has a display
    connected, repeat step 1.
    Expected: The paired device's display shows the same title/artist as
    the system notification.
---
### PLAYER_TC-046: App requests the notification permission once, only after playback starts, on Android 13+
**Story:** JWP-40
**Jira Issue ID:** JWP-40
**Priority:** Medium
**Automatable (Appium):** No (requires driving/observing the OS's own
                       permission-prompt dialog, and the behavior is
                       conditional on API level, same reasoning as the
                       system folder/file picker dialogs above)
**Test Data:** Fresh app install / cleared app data, notification permission
           not yet determined, device running Android 13 (API 33) or higher;
           Root/seek_test.mp3
**Steps:**
 1. Launch the app fresh and reach the main screen without starting playback.
    Expected: No notification-permission dialog appears.
 2. Tap seek_test.mp3 to begin playback for the first time.
    Expected: The system POST_NOTIFICATIONS permission dialog appears.
 3. Respond to the dialog (either Allow or Deny), then pause and resume
    playback.
    Expected: The dialog does not appear a second time.
---
### PLAYER_TC-047: Denying the notification permission leaves playback controls working, with no notification and no crash
**Story:** JWP-40
**Jira Issue ID:** JWP-40
**Priority:** Medium
**Automatable (Appium):** No (requires driving the OS's own permission
                       dialog to Deny, same reasoning as PLAYER_TC-046)
**Test Data:** Fresh app install / cleared app data, device running Android 13
           (API 33) or higher; Root/seek_test.mp3
**Steps:**
 1. On first playback start, deny the POST_NOTIFICATIONS permission when
    prompted.
    Expected: App does not crash; playback continues normally.
 2. Use play/pause, seek, and next/previous (or a connected Bluetooth
    headset's controls).
    Expected: All controls keep working exactly as they would with the
    permission granted.
 3. Pull down the system notification shade.
    Expected: No playback notification is present.
---
### PLAYER_TC-048: Granted playback notification reflects play/pause state, has working controls, and opens MainActivity when tapped
**Story:** JWP-40
**Jira Issue ID:** JWP-40
**Priority:** Medium
**Automatable (Appium):** No (system notification panel is external Android
                       System UI, not the app's own Compose tree, same
                       reasoning as PLAYER_TC-045)
**Test Data:** Root/seek_test.mp3; Root/FolderA/ (track_a1.mp3, track_a2.mp3);
           notification permission already granted
**Steps:**
 1. Play seek_test.mp3, then pull down the system notification shade.
    Expected: A media-style notification is visible with a "pause" icon
    (matching the currently-playing state).
 2. Tap pause in the notification.
    Expected: Icon switches to "play" in the notification, and the app's
    own mini player shows paused too.
 3. Tap play, then tap next/previous in the notification.
    Expected: Playback advances/returns to the corresponding track in
    Root/FolderA/, matching the app's own mini player.
 4. Background the app, then tap the body of the notification (not one of
    its controls).
    Expected: MainActivity opens and comes to the foreground.
---
### PLAYER_TC-049: Notification disappears and the foreground service ends once nothing is playing
**Story:** JWP-40
**Jira Issue ID:** JWP-40
**Priority:** Medium
**Automatable (Appium):** No (system notification panel and foreground-
                       service lifecycle are external to the app's own UI,
                       same reasoning as PLAYER_TC-045)
**Test Data:** Root/FolderA/ (track_a1.mp3, track_a2.mp3 - 2-file queue);
           white_noise_sample.mp3; notification permission already granted
**Steps:**
 1. Play track_a1.mp3, tap "next" to reach track_a2.mp3 (last in queue), and
    let it play to completion without interacting with controls (per
    PLAYER_TC-028), then pull down the notification shade.
    Expected: The playback notification is gone.
 2. Start white noise, then tap the white-noise button again to stop it,
    then pull down the notification shade.
    Expected: The playback notification is gone here too.
 3. With nothing playing, background the app (home button), then check the
    notification shade and the recent-apps/task list.
    Expected: No lingering playback notification, and the app is not shown
    as running a foreground service.
---
### PLAYER_TC-050: Tapping the seek bar seeks using the currently playing track's own duration, not the first track played this session
**Story:** JWP-41
**Jira Issue ID:** JWP-41
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/genre_c/artist_a/song_a.mp3 (~75s); Root/genre_c/artist_a/song_b.mp3
           (~35s)
**Steps:**
 1. Play song_a.mp3 (the first track played this app session) and let it
    begin advancing.
 2. Play song_b.mp3 (a different track in the same folder, with a different
    known duration).
 3. Tap the horizontal midpoint of the seek bar.
    Expected: Elapsed time jumps to approximately "00:18" (50% of
    song_b.mp3's own ~35s duration), not a position computed from
    song_a.mp3's ~75s duration.
---
### PLAYER_TC-052: Mini player shows the track's total duration next to the elapsed time
**Story:** JWP-44
**Jira Issue ID:** JWP-44
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Root/genre_c/artist_a/song_a.mp3 (~75s)
**Steps:**
 1. Play song_a.mp3 and wait for the elapsed time to begin advancing.
    Expected: The elapsed time text reads "<elapsed> / <total>" (e.g.
    "00:05 / 01:15") - the track's own duration shown after a " / "
    separator, not just the bare elapsed value.
---
### PLAYER_TC-053: Elapsed and total time switch from MM:SS to H:MM:SS once playback passes the one-hour mark
**Story:** JWP-44
**Jira Issue ID:** JWP-44
**Priority:** Low
**Automatable (Appium):** No (would require an audio fixture file longer
                       than an hour and holding playback/seek for that
                       long to observe in a test run, impractical in
                       practice, same reasoning as the white-noise loop
                       case above)
**Test Data:** An audio file with a duration over one hour
**Steps:**
 1. Play a track over an hour long and let (or seek) elapsed time past the
    one-hour mark.
    Expected: The elapsed time text switches format from "MM:SS / MM:SS"
    to "H:MM:SS / H:MM:SS" (e.g. "1:00:05 / 1:05:00") for both the elapsed
    and total components together.
---
### PLAYER_TC-074: Tapping the mini player's title navigates to the current track's folder and highlights it
**Story:** JWP-50
**Jira Issue ID:** JWP-50
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/genre_c/artist_a/ (song_a.mp3, song_b.mp3)
**Steps:**
 1. Play song_b.mp3 (Root/genre_c/artist_a/song_b.mp3), then navigate back up to Root/ so
    the main screen is no longer showing artist_a/'s contents.
 2. Tap the mini player's title/artist text.
    Expected: Main screen navigates to Root/genre_c/artist_a/ and song_b.mp3's row is
    highlighted (inverted/highlighted colors, same mechanism as PLAYER_TC-011).
 3. Tap song_a.mp3's row to start playing it instead.
    Expected: song_a.mp3 is now playing and its row is highlighted instead; song_b.mp3's
    row is no longer highlighted (the highlight follows the newly-played track).

## Epic: White Noise

---
### PLAYER_TC-029: Selecting a white noise file persists it and updates the button label
**Story:** PLAYER-020
**Jira Issue ID:** JWP-23
**Priority:** Medium
**Automatable (Appium):** No (system file picker / DocumentsUI is out of app control)
**Test Data:** white_noise_sample.mp3
**Steps:**
 1. Open Settings, note the white-noise button reads "Select File".
 2. Tap the button and pick white_noise_sample.mp3 in the system file
    picker.
 3. Confirm the button now reads "white_noise_sample".
 4. Force-stop and relaunch the app, reopen Settings.
    Expected: Button still reads "white_noise_sample" (selection survived
    restart).
---
### PLAYER_TC-030: Play/pause button toggles white noise playback
**Story:** PLAYER-021
**Jira Issue ID:** JWP-24
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** white_noise_sample.mp3 already selected in Settings
**Steps:**
 1. In Settings, tap the white-noise play/pause button.
    Expected: Icon switches to "pause" and audio is audible/playing.
 2. Tap the button again.
    Expected: Icon switches back to "play" and audio stops.
---
### PLAYER_TC-031: White noise loops continuously past the end of the file
**Story:** PLAYER-021
**Jira Issue ID:** JWP-24
**Priority:** Low
**Automatable (Appium):** No (verifying continued playback across a loop
                       boundary needs audio/position instrumentation, not
                       exposed via standard UI elements on this screen)
**Test Data:** white_noise_sample.mp3 (~5s short file)
**Steps:**
 1. Start white noise playback and let it run for longer than the file's
    duration (e.g. 12 seconds for a 5s file).
    Expected: Audio is still playing continuously with no gap or stop
    (it looped at least once) and the play/pause button still shows
    "pause".
---
### PLAYER_TC-032: Starting white noise stops the currently playing library track
**Story:** PLAYER-022
**Jira Issue ID:** JWP-25
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/seek_test.mp3; white_noise_sample.mp3 already selected
**Steps:**
 1. Play seek_test.mp3 from the library.
 2. Open Settings and tap the white-noise play button.
    Expected: White noise begins playing; seek_test.mp3 is no longer
    playing (mini player no longer shows it advancing/playing).
---
### PLAYER_TC-033: Pressing play in the mini player while white noise is active restarts the last library track from 0:00
**Story:** PLAYER-022
**Jira Issue ID:** JWP-25
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Root/seek_test.mp3; white_noise_sample.mp3
**Steps:**
 1. Play seek_test.mp3, let it reach ~0:15, then start white noise
    (stopping seek_test.mp3 per PLAYER_TC-032).
 2. Return to the main screen and tap the mini player's play button.
    Expected: White noise stops; seek_test.mp3 starts playing again from
    0:00 (not resumed from 0:15).

## Epic: App Shell & Layout

---
### PLAYER_TC-034: Splash screen shows "jw player" for 1.5 seconds on launch
**Story:** PLAYER-023
**Jira Issue ID:** JWP-26
**Priority:** Low
**Automatable (Appium):** Yes
**Test Data:** None
**Steps:**
 1. Launch the app and immediately capture the screen.
    Expected: A black screen showing "jw player" as a single line of
    text is visible.
 2. Wait 1.5 seconds and capture the screen again.
    Expected: Splash screen is gone; main screen (library browser or
    "set the root folder" prompt) is now visible.
---
### PLAYER_TC-035: App uses a dark theme throughout, including system bars
**Story:** PLAYER-024
**Jira Issue ID:** JWP-27
**Priority:** Low
**Automatable (Appium):** No (color-scheme verification needs screenshot/
                       visual comparison tooling, not standard element
                       assertions)
**Test Data:** None
**Steps:**
 1. Visually inspect the library browser, mini player, and Settings
    screen, plus the status bar and navigation bar.
    Expected: All screens use a dark background with light text/icons;
    status bar and navigation bar are styled dark to match.
---
### PLAYER_TC-066: Splash screen shows the app version below the title, at 2/3 its font size
**Story:** JWP-48
**Jira Issue ID:** JWP-48
**Priority:** Low
**Automatable (Appium):** No (the new version text has no testTag/resource-id
                       of its own, so it cannot be targeted under this
                       project's testTag-only locator strategy; confirming
                       the 2/3 relative font size also needs visual
                       comparison, not a standard element assertion, same
                       reasoning as PLAYER_TC-035 and PLAYER_TC-063 above)
**Test Data:** None
**Steps:**
 1. Launch the app and immediately capture the screen (within the 1.5s
    splash window, per PLAYER_TC-034).
    Expected: Below the "jw player" text, "v0.9" is visible in the same
    rainbow-gradient bold style, at roughly 2/3 the font size of "jw player".
---
### PLAYER_TC-067: Settings screen shows the app version, centered, at the bottom
**Story:** JWP-48
**Jira Issue ID:** JWP-48
**Priority:** Low
**Automatable (Appium):** No (the new version text has no testTag/resource-id
                       of its own, so it cannot be targeted under this
                       project's testTag-only locator strategy, same
                       reasoning as PLAYER_TC-066 above)
**Test Data:** None
**Steps:**
 1. Open Settings and look at the bottom of the screen.
    Expected: "v0.9" is visible, centered horizontally, below the root
    folder button and anchored to the bottom of the screen.
---

## Epic: Accessibility

---
### PLAYER_TC-036: Folder rows, file rows, and the pinned header announce "folder <name>" / "file <name>"
**Story:** PLAYER-025
**Jira Issue ID:** JWP-28
**Priority:** High
**Automatable (Appium):** Yes (locate via accessibility id / content-desc)
**Test Data:** Root/FolderA/ (contains FolderA1, track_a1.mp3, track_a2.mp3)
**Steps:**
 1. Navigate to Root/FolderA/.
 2. Query the accessibility tree (e.g. driver.findElement(AccessibilityId,
    "folder FolderA1")) for the subfolder row.
    Expected: Element is found and is clickable.
 3. Query for accessibility id "file track_a1" (display name, extension
    stripped per DirectoryLister.displayName).
    Expected: Element is found and is clickable.
 4. Query for accessibility id "folder FolderA" (the pinned header).
    Expected: Element is found; tapping it navigates up to Root/.
---
### PLAYER_TC-037: Scroll-edge arrows announce descriptive text, not silent/decorative
**Story:** PLAYER-025
**Jira Issue ID:** JWP-28
**Priority:** Medium
**Automatable (Appium):** Yes (locate via accessibility id / content-desc)
**Test Data:** many_items/ (30+ entries, overflows one screen)
**Steps:**
 1. Navigate to Root/many_items/.
 2. Query for accessibility id "More folders or files below".
    Expected: Element is found (down arrow is showing since content
    overflows).
 3. Scroll down partway and query for accessibility id "More folders or
    files above".
    Expected: Element is found (up arrow is now showing).
---
### PLAYER_TC-038: Mini player's title, elapsed time, and seek bar are individually labeled
**Story:** PLAYER-025
**Jira Issue ID:** JWP-28
**Priority:** Medium
**Automatable (Appium):** Yes (locate via accessibility id / content-desc)
**Test Data:** Root/seek_test.mp3
**Steps:**
 1. Play seek_test.mp3.
 2. Query for an element whose content-desc starts with "Now playing:".
    Expected: Element is found and its content-desc includes the track
    title.
 3. Query for an element whose content-desc starts with "Elapsed time".
    Expected: Element is found and its content-desc includes the current
    MM:SS value (distinct from the visible "00:0X" text node).
 4. Query for accessibility id "Seek bar".
    Expected: Element is found and is a distinct, targetable element
    (not just an unlabeled drag region).
---
### PLAYER_TC-039: Mini player play/pause button's description reflects current state
**Story:** PLAYER-025
**Jira Issue ID:** JWP-28
**Priority:** High
**Automatable (Appium):** Yes (locate via accessibility id / content-desc)
**Test Data:** Root/seek_test.mp3
**Steps:**
 1. Play seek_test.mp3.
    Expected: An element with accessibility id "Pause" is present (not
    the generic "Play or pause").
 2. Tap it to pause playback.
    Expected: The same button now exposes accessibility id "Play" instead
    of "Pause".
---
### PLAYER_TC-040: Press-and-hold seek buttons are exposed as labeled, actionable buttons
**Story:** PLAYER-025
**Jira Issue ID:** JWP-28
**Priority:** Medium
**Automatable (Appium):** Yes (locate via accessibility id / content-desc;
                       actual hold-gesture activation via a screen
                       reader's simulated tap is a known limitation, not
                       covered by this test case)
**Test Data:** Root/seek_test.mp3
**Steps:**
 1. Play seek_test.mp3.
 2. Query for accessibility id "Seek backward".
    Expected: Element is found and its accessibility role is Button.
 3. Query for accessibility id "Seek forward".
    Expected: Element is found and its accessibility role is Button.
---
### PLAYER_TC-041: Settings root-folder and white-noise-file buttons announce dynamic descriptions
**Story:** PLAYER-025
**Jira Issue ID:** JWP-28
**Priority:** Medium
**Automatable (Appium):** Yes (locate via accessibility id / content-desc)
**Test Data:** Fresh app data (nothing selected yet); Root/ folder; white_noise_sample.mp3
**Steps:**
 1. Open Settings before anything is selected.
    Expected: Root-folder button exposes accessibility id "Select root
    folder"; white-noise button exposes accessibility id "Select white
    noise file".
 2. Select Root/ as the root folder and white_noise_sample.mp3 as the
    white noise file.
    Expected: Root-folder button now exposes accessibility id "folder
    Root"; white-noise button now exposes accessibility id "file
    white_noise_sample".
---
### PLAYER_TC-042: White noise play/pause button's description reflects current state
**Story:** PLAYER-025
**Jira Issue ID:** JWP-28
**Priority:** Medium
**Automatable (Appium):** Yes (locate via accessibility id / content-desc)
**Test Data:** white_noise_sample.mp3 already selected in Settings
**Steps:**
 1. Open Settings.
    Expected: An element with accessibility id "Play white noise" is
    present.
 2. Tap it to start white noise playback.
    Expected: The same button now exposes accessibility id "Pause white
    noise" instead of "Play white noise".
---

## Epic: Favorites

---
### PLAYER_TC-054: Long-pressing a folder adds it to the favorites list, without duplicating on a repeat long-press
**Story:** JWP-46
**Jira Issue ID:** JWP-46
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/genre_d/ (empty folder, no subfolders or files)
**Steps:**
 1. Navigate to Root/ and long-press "genre_d".
 2. Long-press "genre_d" again.
 3. Tap the favorites (star) icon.
    Expected: Favorites list shows exactly one entry, "genre_d
    (device_farm_extra_data)" - not two.
---
### PLAYER_TC-055: Long-pressing a folder shows an "Added to favorites" toast, using the same mechanism as "added to queue"
**Story:** JWP-46
**Jira Issue ID:** JWP-46
**Priority:** Low
**Automatable (Appium):** No (verifying a transient system Toast overlay -
                       rendered outside the app's own Compose tree and
                       auto-dismissed after ~2s - is flaky/opaque to
                       automate reliably in practice, same reasoning as the
                       system notification panel cases above)
**Test Data:** Root/genre_d/
**Steps:**
 1. Navigate to Root/ and long-press "genre_d".
    Expected: A brief toast reading "Added to favorites" appears near the
    bottom of the screen, matching the look, position, and duration of the
    existing "Added to queue" toast.
 2. Long-press "genre_d" again (already favorited).
    Expected: No toast appears the second time.
---
### PLAYER_TC-056: Tapping the favorites (star) icon next to Settings opens the favorites list
**Story:** JWP-46
**Jira Issue ID:** JWP-46
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/genre_d/
**Steps:**
 1. Navigate to Root/ and long-press "genre_d" to favorite it.
 2. Tap the star-outline icon in the top-right corner, directly left of the
    settings gear icon.
    Expected: The favorites list screen opens and shows "genre_d
    (device_farm_extra_data)".
---
### PLAYER_TC-057: Empty favorites list shows the "tap and hold" placeholder message
**Story:** JWP-46
**Jira Issue ID:** JWP-46
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Fresh app install / cleared app data (nothing favorited yet)
**Steps:**
 1. Tap the favorites icon with no favorites saved.
    Expected: Screen shows the text "Tap and hold a folder to add to
    favorites" instead of a list.
---
### PLAYER_TC-058: Favorites list entries show as "<folder name> (<parent folder name>)", sorted alphabetically by folder name
**Story:** JWP-46
**Jira Issue ID:** JWP-46
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Root/genre_d/, Root/genre_e/ (both empty folders directly
           under the root)
**Steps:**
 1. Navigate to Root/ and long-press "genre_e", then long-press "genre_d"
    (favorited in reverse alphabetical order).
 2. Tap the favorites icon.
    Expected: Favorites list shows "genre_d (device_farm_extra_data)" above
    "genre_e (device_farm_extra_data)" - alphabetical by folder name, not
    the order they were added.
---
### PLAYER_TC-059: Favorite entry text is clipped rather than wrapped when it overflows the screen width
**Story:** JWP-46
**Jira Issue ID:** JWP-46
**Priority:** Low
**Automatable (Appium):** No (verifying clipped-not-wrapped text rendering
                       needs visual/layout comparison beyond standard
                       element-text assertions, same reasoning as the
                       marquee-scroll case above; current fixture data has
                       no folder/parent name combination long enough to
                       naturally overflow the screen)
**Test Data:** A favorited folder whose "<folder name> (<parent folder
           name>)" label is wider than the screen
**Steps:**
 1. Favorite a folder whose combined name/parent label overflows the
    screen width, then open the favorites list.
    Expected: The entry's text is cut off at the screen edge on a single
    line - it does not wrap onto a second line.
---
### PLAYER_TC-060: Tapping a favorite with playable files navigates to it, plays its first file, and clears the current queue
**Story:** JWP-46
**Jira Issue ID:** JWP-46
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/genre_c/artist_a/ (song_a.mp3, song_b.mp3)
**Steps:**
 1. Play song_b.mp3 directly (Root/genre_c/artist_a/song_b.mp3), the second
    of the two files in that folder.
 2. Navigate back up to Root/genre_c/ and long-press "artist_a" to favorite
    it, then open the favorites list.
 3. Tap "artist_a (genre_c)".
    Expected: App navigates to Root/genre_c/artist_a/ and starts playing
    song_a.mp3 (the folder's first file) from 0:00 - not resuming
    song_b.mp3 where playback was left - confirming the previous queue was
    replaced.
 4. Tap "next".
    Expected: Playback advances to song_b.mp3, confirming the new queue
    correctly contains both of this folder's files.
---
### PLAYER_TC-061: Tapping a favorite with no playable files just navigates there, without starting or stopping playback
**Story:** JWP-46
**Jira Issue ID:** JWP-46
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Root/genre_c/artist_a/song_a.mp3; Root/genre_d/ (empty folder)
**Steps:**
 1. Play song_a.mp3 and let it begin advancing.
 2. Navigate back up to Root/ and long-press "genre_d" to favorite it, then
    open the favorites list.
 3. Tap "genre_d (device_farm_extra_data)".
    Expected: App navigates to Root/genre_d/'s (empty) listing; song_a.mp3
    continues playing uninterrupted (still advancing, not reset to 0:00 or
    stopped).
---
### PLAYER_TC-062: Long-pressing a favorite removes it from the list
**Story:** JWP-46
**Jira Issue ID:** JWP-46
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/genre_d/
**Steps:**
 1. Navigate to Root/ and long-press "genre_d" to favorite it, then open
    the favorites list and confirm "genre_d (device_farm_extra_data)" is
    present.
 2. Long-press the "genre_d (device_farm_extra_data)" entry.
    Expected: The entry is removed; since it was the only favorite, the
    list now shows the "Tap and hold a folder to add to favorites"
    placeholder message.
---
### PLAYER_TC-063: Favorites icon renders as a filled, rounded-point star
**Story:** JWP-47
**Jira Issue ID:** JWP-47
**Priority:** Low
**Automatable (Appium):** No (the icon's own testTag is unchanged between the
                       old outlined-star asset and the new filled/rounded
                       one, so there is no testTag/resource-id distinguishing
                       them - confirming which drawable asset is actually
                       rendered needs visual/screenshot comparison, not a
                       standard element assertion, same reasoning as the
                       dark-theme case above)
**Test Data:** None
**Steps:**
 1. Visually inspect the favorites icon in the top-right corner of the
    main screen.
    Expected: Icon is a solid (filled) star with rounded points, not the
    previous thin-outline star.
---
### PLAYER_TC-064: Favorites icon sits close to the settings gear icon
**Story:** JWP-47
**Jira Issue ID:** JWP-47
**Priority:** Low
**Automatable (Appium):** Yes
**Test Data:** None
**Steps:**
 1. On the main screen, compare the horizontal gap between the favorites
    icon and the settings icon against the favorites icon's own width.
    Expected: The gap is smaller than the icon's width (icons sit close
    together), rather than a full icon-width or more apart.
---
### PLAYER_TC-065: Every favorites list entry shows a folder icon next to its label
**Story:** JWP-47
**Jira Issue ID:** JWP-47
**Priority:** Low
**Automatable (Appium):** No (the folder icon is purely decorative -
                       contentDescription is explicitly null and it carries
                       no testTag/resource-id of its own - so it cannot be
                       targeted under this project's testTag-only locator
                       strategy; per CLAUDE.md, contentDescription is never
                       used as a locator)
**Test Data:** Root/genre_d/
**Steps:**
 1. Navigate to Root/ and long-press "genre_d" to favorite it, then open
    the favorites list.
    Expected: A folder icon is visible to the left of the "genre_d
    (device_farm_extra_data)" label.
---

## Epic: Queue

---
### PLAYER_TC-068: Queue icon sits close to the favorites icon
**Story:** JWP-49
**Jira Issue ID:** JWP-49
**Priority:** Low
**Automatable (Appium):** Yes
**Test Data:** None
**Steps:**
 1. On the main screen, compare the horizontal gap between the queue icon
    and the favorites icon against the queue icon's own width.
    Expected: The gap is smaller than the icon's width (icons sit close
    together), rather than a full icon-width or more apart.
---
### PLAYER_TC-069: Queue icon renders as a dog-eared "document" icon
**Story:** JWP-49
**Jira Issue ID:** JWP-49
**Priority:** Low
**Automatable (Appium):** No (the icon's own testTag doesn't distinguish
                       which drawable asset is rendered - confirming it
                       looks like a dog-eared sheet of paper needs visual/
                       screenshot comparison, not a standard element
                       assertion, same reasoning as PLAYER_TC-063 above)
**Test Data:** None
**Steps:**
 1. Visually inspect the queue icon in the top-right corner of the main
    screen, to the left of the favorites icon.
    Expected: Icon is a sheet-of-paper "document" icon with a dog-eared
    (folded) corner.
---
### PLAYER_TC-070: Tapping the queue icon opens the queue screen, showing queued songs as "<title> (<folder>)"
**Story:** JWP-49
**Jira Issue ID:** JWP-49
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/genre_c/artist_a/song_a.mp3
**Steps:**
 1. Navigate to Root/genre_c/artist_a/ and long-press "song_a" to add it to
    the queue.
 2. Tap the queue icon.
    Expected: The queue screen opens and shows "song_a (artist_a)" - the
    song's title followed by its containing folder's name in parentheses.
---
### PLAYER_TC-071: Empty queue list shows the "tap and hold" placeholder message
**Story:** JWP-49
**Jira Issue ID:** JWP-49
**Priority:** Medium
**Automatable (Appium):** Yes
**Test Data:** Fresh app install / cleared app data (nothing queued yet)
**Steps:**
 1. Tap the queue icon with nothing queued.
    Expected: Screen shows the text "Tap and hold a song to add it to the
    queue" instead of a list.
---
### PLAYER_TC-072: Every queued song shows a music-note icon next to its label
**Story:** JWP-49
**Jira Issue ID:** JWP-49
**Priority:** Low
**Automatable (Appium):** No (the music-note icon is purely decorative -
                       contentDescription is explicitly null and it carries
                       no testTag/resource-id of its own - so it cannot be
                       targeted under this project's testTag-only locator
                       strategy; per CLAUDE.md, contentDescription is never
                       used as a locator, same reasoning as PLAYER_TC-065
                       above)
**Test Data:** Root/genre_c/artist_a/song_a.mp3
**Steps:**
 1. Navigate to Root/genre_c/artist_a/ and long-press "song_a" to add it to
    the queue, then tap the queue icon.
    Expected: A music-note icon is visible to the left of the "song_a
    (artist_a)" label.
---
### PLAYER_TC-073: Long-pressing a queued song removes it from the queue list
**Story:** JWP-49
**Jira Issue ID:** JWP-49
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/genre_c/artist_a/ (song_a.mp3, song_b.mp3)
**Steps:**
 1. Navigate to Root/genre_c/artist_a/ and long-press "song_a", then
    long-press "song_b" to queue both, then tap the queue icon.
    Expected: Queue screen shows both "song_a (artist_a)" and "song_b
    (artist_a)".
 2. Long-press the "song_a (artist_a)" entry.
    Expected: "song_a (artist_a)" is removed from the list; "song_b
    (artist_a)" remains present.
---
### PLAYER_TC-075: Tapping a queued song navigates to its folder, highlights it, and returns to the main screen
**Story:** JWP-50
**Jira Issue ID:** JWP-50
**Priority:** High
**Automatable (Appium):** Yes
**Test Data:** Root/genre_c/artist_a/ (song_a.mp3, song_b.mp3)
**Steps:**
 1. Navigate to Root/genre_c/artist_a/ and long-press "song_b" to add it to the queue, then
    navigate back up to Root/ and tap the queue icon.
 2. Tap the "song_b (artist_a)" entry in the queue list.
    Expected: The queue screen closes, returning to the main screen; the main screen now
    shows Root/genre_c/artist_a/'s contents with song_b.mp3's row highlighted.
---
