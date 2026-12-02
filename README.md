# MY (MartinYoun) Family HQ — Android app

A small Android app (icon: "MyFamilyHQ") that opens the family planner
https://claude.ai/artifact/2XSuD9XkUpP1VTiaZNcqR2 in a Chrome tab.

Because it uses Chrome's claude.ai sign-in, it always shows the **live** app:
changes save, and Email updates (Gmail + Claude) work. Nothing needs rebuilding
when the planner is updated.

## Build the APK (free, ~5 minutes, no software to install)
1. Sign in at https://github.com and create a new **private** repository (e.g. `family-hq-android`).
2. On the repo page choose **Add file → Upload files**, drag in **everything inside this folder**
   (including the hidden `.github` folder — on a Mac press Cmd+Shift+. to show it), then **Commit**.
3. Open the **Actions** tab. The "Build MyFamilyHQ APK" run starts by itself (or click **Run workflow**).
4. When it shows a green tick, open the run and download **MyFamilyHQ-apk** (a zip containing `MyFamilyHQ.apk`).

## Install on the phone
Easiest: on the phone, open https://github.com/jamesjwyoun-code/family-hq-android/releases/latest/download/MyFamilyHQ.apk — every build publishes a release with the APK.

1. Send `MyFamilyHQ.apk` to the phone (email, Google Drive, or USB) and tap it.
2. Allow "Install unknown apps" for the app you opened it from when Android asks.
3. Open **MyFamilyHQ**. The first time, sign in to claude.ai in the Chrome tab if asked.

Requirements: Android 8 or newer, Google Chrome installed (Edge/Samsung Internet/Firefox also work).

## Windows app (MyFamilyHQ.exe)
`windows/myfamilyhq.py` is a small Python launcher that opens the live planner in its own
window (Chrome or Edge "app" mode, sharing that browser's claude.ai sign-in).
Any push that changes `windows/**` builds `MyFamilyHQ.exe` with PyInstaller on GitHub Actions
("Build MyFamilyHQ for Windows") and publishes it to the `windows` release:

https://github.com/jamesjwyoun-code/family-hq-android/releases/download/windows/MyFamilyHQ.exe

That release is never marked "latest", so the Android download link above keeps pointing at the APK.
The .exe is unsigned: the first time, Windows SmartScreen may say "Windows protected your PC" —
click **More info → Run anyway**. Windows 10/11; needs Chrome or Edge (Edge is built in).
