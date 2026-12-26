<div align="center">

<img src="docs/images/logo.svg" width="112" alt="risco logo: a white lowercase r on a black rounded square">

# risco

**A home screen for Android that you use with one thumb.**

[![Checks](https://github.com/kayfgit/risco/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/kayfgit/risco/actions/workflows/ci.yml)
![Android 11 or later](https://img.shields.io/badge/Android-11%2B-777777)
![No internet permission](https://img.shields.io/badge/internet%20permission-none-777777)
[![License: GPL v3 or later](https://img.shields.io/badge/license-GPL--3.0--or--later-777777)](LICENSE)

### [Download the latest version](https://github.com/kayfgit/risco/releases/latest)

[Install](#install) · [Using risco](#using-risco) · [Commands](#commands) · [For developers](#for-developers) · [Changelog](CHANGELOG.md)

<img src="docs/demo/demo.gif" width="360" alt="risco on a phone: one stroke from the letters opens Calculator; three apps called Authenticator look the same until :icons on shows which is Google's">

</div>

<br>

## TL;DR

- **What it is:** a replacement for your phone's home screen. Instead of pages of icons, there's a
  column of letters on the edge, and every app is one thumb stroke away.
- **Who it's for:** anyone who knows which app they want and doesn't want to hunt for it. It works
  with either thumb, and with TalkBack.
- **What it costs you:** nothing. It's free, has no ads, can't go online, and does nothing in the
  background.
- **How to get it:** download it, open it, and make it your home screen when you're ready. The
  steps are [below](#install).

| Quick facts | |
|---|---|
| Download size | 145 KB |
| Memory | About 40 MB while it's your home screen |
| Start-up | Your apps are back about a fifth of a second after the phone restarts |
| Battery | Nothing runs in the background, so it only uses battery while you're looking at it |
| Internet | None. risco has no permission to go online, so nothing about you leaves the phone |
| Permissions | Two: opening the notification shade, and asking Android to uninstall an app you chose |
| Price | Free, no ads, open source |
| Phones | Android 11 or newer |
| Languages | English, German, Portuguese, Spanish, French, Russian, Japanese |

## What it does

### One stroke to any app

Press the letters, slide to the one you want, slide to the app, let go. The letters never move, so
your thumb learns where things are.

<p align="center"><img src="docs/images/stroke.png" width="360" alt="The apps under C listed next to the letters, with a finger on Calculator, which is highlighted"></p>

### Search that also takes commands

Swipe up and type a few letters of an app, or its initials: *gm* finds *Google Maps*. Start with a
colon and you can change risco itself, with suggestions as you type.

<p align="center"><img src="docs/images/search.png" width="360" alt="With :ic typed, the suggestion above the keyboard reads: :icons, Show or hide app icons"></p>

### Only names, or icons too

risco starts with plain names. If some of your apps are called the same, `:icons on` adds small
grey icons to tell them apart.

<p align="center"><img src="docs/images/icons.png" width="360" alt="Three apps named Authenticator, each with its own grey icon, and a finger on the second"></p>

### And also

- **Your favourites on home,** along with widgets, websites and chats.
- **Your own names** for apps, and the ones you don't want to see hidden.
- **Letters for your language:** a Russian phone gets А to Я as well, a Japanese one the kana rows.
- **App shortcuts,** like New message or New tab, by holding an app.

## Install

1. On your phone, open the [latest release](https://github.com/kayfgit/risco/releases/latest) and
   download `risco-<version>.apk`.
2. Open the download. Android asks once to allow installs from your browser; allow it.
3. Open risco to try it. It doesn't replace your home screen until you type `:default` in search
   and pick it.

To update, install the newer release the same way: your pins and settings stay. To go back to
your old home screen, type `:default` and pick it, or uninstall risco.

## Using risco

| To | Do this |
|---|---|
| Open an app | Press the letters on either edge, slide to a letter, slide off towards the list, slide to the app, let go |
| Change your mind | Let go on the letters or past the far end of the list, or slide back onto the letters for another one |
| Search | Swipe up, type, press Enter. It ignores accents and matches word starts and initials (`gm` finds Google Maps) |
| See notifications | Swipe down |
| Use an app's shortcuts (New message, New tab…) | Hold the app on home or in search |
| Add an app to home, hide it, or uninstall it | Hold the app on home or in search |
| Add a website or chat to home | Use that app's own "Add to home screen", then confirm. Hold it to remove it |
| Rename an app or shortcut | Hold it, then Rename. Search still finds it by its old name |
| Change wallpaper, add widgets, turn icons on | Hold empty space on home |
| Move, resize or remove a widget | Hold it, then drag it, drag a corner, or tap Remove. Tap elsewhere when done |

There are letters on both edges, one for each thumb, but only the one you used last is shown.
Press the other edge and it takes over. A letter with no apps hands over to the nearest one that
has some.

The letters come from your phone's languages, plus A to Z: a Russian phone gets А to Я as well,
a Japanese one the kana rows. For a shorter column, `:alphabet` picks one alphabet only, and
names in other scripts are spelled in it ("Камера" goes under K on `:alphabet english`).

risco follows your phone's language unless `:language` gives it its own. Commands are always
typed in English.

App shortcuts, and websites or chats added to home, need risco to be your home screen
(`:default`): Android only shares them with the home screen.

### Commands

Type these in search. Anything that takes an app suggests matches as you type, and Enter picks
the one at the bottom.

| Command | What it does |
|---|---|
| `:pin <app>` / `:unpin <app>` | Add to or remove from home. `:unpin` also takes shortcuts |
| `:rename <app>` | Give an app or shortcut your own name |
| `:hide <app>` / `:unhide <app>` | Take an app off the letters and out of search, or bring it back |
| `:info <app>` | Android's page for the app |
| `:rm <app>` | Uninstall |
| `:widget <widget>` | Add a widget to the top of home |
| `:wallpaper` | The phone's wallpaper picker |
| `:icons <on\|off>` | Grey icons beside app names. Off by default |
| `:alphabet <name>` | Which letters to show: `default`, `english`, `russian`, `japanese`, `greek`, `korean`, `arabic`, `hebrew`, `hindi` or `thai` |
| `:language` | Android's page for risco's own language (Android 13 and up) |
| `:menu` | What holding empty space opens |
| `:set` | Android settings |
| `:default` | Choose your home screen |
| `:q` | Close search |

### With TalkBack or Switch Access

Each letter is a button: touch or swipe to it to hear "G, 10 apps", and double-tap for a menu of
its apps. Search, notifications, and wallpaper and widgets are in the actions menu of every letter
and pinned app, since swipes and holds on home go to TalkBack. A widget's actions menu moves,
resizes and removes it a step at a time.

## For developers

### Build

You need JDK 17 and the Android SDK (platform 34, build-tools 34). Android Studio isn't needed.

```powershell
.\gradlew.bat test              # the drag, search and commands, no phone needed
.\gradlew.bat spotlessApply     # format (ktlint)
.\gradlew.bat lint              # Android Lint; any warning fails
.\install-local.ps1             # build, install on the connected phone, open
```

A copy you build yourself is signed with a different key from the releases, so it can't update a
release install or the other way round. Uninstall one before installing the other. Installing
doesn't replace the phone's launcher; that only happens with `:default`.

### Contributing

Issues and pull requests are welcome.

1. Make a branch for one change; nothing goes to `main` directly.
2. Write a test with every feature. For a bug, write the failing test first, then fix it.
3. Before pushing, run `spotlessApply`, `lint` and `test` (above). CI runs the same checks plus a
   release build on every pull request, and keeps the APK for two weeks under the run's artifacts.
4. Add a line under Unreleased in `CHANGELOG.md` saying what changed, in plain words.

Two rules shape risco:

- **Everything can be changed by the user.** Every behaviour or look needs a way to change it, as
  a command or a gesture, not a preset menu.
- **Plain words on screen.** Menus and messages use plain, capitalised words ("Uninstall", not
  `rm`). Commands stay short because they're typed.

### More

<details>
<summary><b>What's where</b></summary>
<br>

```
app/src/main/java/com/kayf/risco/   the app (Kotlin, no libraries beyond Kotlin's own)
app/src/main/res/                   layouts, strings, and the six translations (values-xx)
app/src/test/java/com/kayf/risco/   unit tests, run on the PC (Robolectric for Android parts)
docs/design.md                      where risco might go next, with the reasoning
docs/model.py, docs/usage.py        the timing model and launch statistics behind design.md
docs/demo/                          the README's GIF and the scripts that record it
docs/images/                        the README's logo and still pictures
.github/workflows/                  ci.yml for every push and PR, release.yml for tags
install-local.ps1                   build, install and open on a connected phone
```

| File | |
|---|---|
| [Drag.kt](app/src/main/java/com/kayf/risco/Drag.kt) | The whole gesture, with no Android in it, so it's tested on the PC |
| [RailView.kt](app/src/main/java/com/kayf/risco/RailView.kt) | Feeds touches to `Drag` and draws what it says |
| [Alphabet.kt](app/src/main/java/com/kayf/risco/Alphabet.kt) | Which letters the rail shows, and which letter a name goes under |
| [Fuzzy.kt](app/src/main/java/com/kayf/risco/Fuzzy.kt) | Search ranking and accent folding |
| [Commands.kt](app/src/main/java/com/kayf/risco/Commands.kt) | The `:` line |
| [Apps.kt](app/src/main/java/com/kayf/risco/Apps.kt) | Installed apps, kept up to date by the system |
| [AppCache.kt](app/src/main/java/com/kayf/risco/AppCache.kt) | App names and icons kept between starts, so a restart doesn't read every app again |
| [Store.kt](app/src/main/java/com/kayf/risco/Store.kt) | Pins, hidden apps, names and settings, saved on the phone |
| [Shortcuts.kt](app/src/main/java/com/kayf/risco/Shortcuts.kt) | App shortcuts and pinned websites or chats |
| [Widgets.kt](app/src/main/java/com/kayf/risco/Widgets.kt) | Widgets on home, and how `:widget` names them |
| [WidgetEditor.kt](app/src/main/java/com/kayf/risco/WidgetEditor.kt) | Moving and resizing a widget |
| [Hold.kt](app/src/main/java/com/kayf/risco/Hold.kt) | A press held still, for home's menu and a widget's |
| [HomeRoot.kt](app/src/main/java/com/kayf/risco/HomeRoot.kt) | Swipes and holds on home |
| [Access.kt](app/src/main/java/com/kayf/risco/Access.kt) | TalkBack and Switch Access actions |
| [PinActivity.kt](app/src/main/java/com/kayf/risco/PinActivity.kt) | Confirms a website or chat another app wants on home |
| [MainActivity.kt](app/src/main/java/com/kayf/risco/MainActivity.kt) | Home, search and wiring |

</details>

<details>
<summary><b>Releasing</b></summary>
<br>

1. Raise `versionCode` and `versionName` in `app/build.gradle.kts`.
2. In `CHANGELOG.md`, move what's under Unreleased into a `## <version> - <date>` section that
   starts with a short TL;DR. That section becomes the release notes.
3. Merge to `main`, then tag and push: `git tag v<version>` and `git push origin v<version>`.

The release workflow checks the tag matches the version, runs lint and the tests, builds the APK
signed with the release key from the repository's secrets, checks the signature, and publishes the
release with the APK attached. The key and its password are also in `.env` (never committed) with
the key file outside the repository; both need backing up, since a lost key means no more updates.

</details>

<details>
<summary><b>How the quick facts were measured</b></summary>
<br>

On a Galaxy A36 (Android 17) with 107 apps and icons on, with the phone unlocked:

- **Download size:** `risco-0.2.0.apk` is 144,770 bytes; the current build is 149,326. Release
  builds are shrunk with R8 and use no libraries beyond Kotlin's own.
- **Memory:** `adb shell dumpsys meminfo com.kayf.risco`, sampled every ~0.15 s after
  `am force-stop` and `am start`, peaks at 38–39 MB total PSS and settles at 38 MB. Without the
  app cache (0.2.0), the first second read 150–290 MB, mostly `.apk mmap` from opening every
  app's files to read its name and icon.
- **Start-up:** timed from process start to the rail having every app, over 5 cold starts:
  0.18–0.24 s with the cache, 0.82 s the first time (no cache yet), and 1.4–2.1 s in 0.2.0.
- **Background and internet:** the manifest has two activities and no services, receivers or
  scheduled jobs, and asks only for `EXPAND_STATUS_BAR` and `REQUEST_DELETE_PACKAGES`, with no
  `INTERNET`.

</details>

## License

Copyright (C) 2026 Kayf

risco is free software: you can redistribute it and/or modify it under the terms of the GNU General
Public License as published by the Free Software Foundation, either version 3 of the License, or (at
your option) any later version. See [LICENSE](LICENSE).
