# Google Play (Internal testing)

## One-time setup (James)
1. **Password secret.** GitHub repo → Settings → Secrets and variables → Actions → New repository secret.
   Name `UPLOAD_KEY_PASSWORD`, value: a new strong password (12+ characters). Save it in your password manager.
2. **Make the key.** Actions tab → "Make Google Play upload key (run once)" → Run workflow.
   When it finishes, download the `UPLOAD_KEYSTORE` file from the run's Artifacts (kept for 1 day), unzip it
   and open `UPLOAD_KEYSTORE.txt`.
3. **Key secret.** New repository secret, name `UPLOAD_KEYSTORE`, value: the whole contents of that .txt file.
   Also keep the .txt file somewhere safe (it's encrypted with your password). It's your upload key backup.
4. **Privacy policy page.** Settings → Pages → Source "Deploy from a branch" → branch `main`, folder `/docs` → Save.
   A minute later it's live at https://jamesjwyoun-code.github.io/family-hq-android/privacy.html
5. Actions → "Build MyFamilyHQ APK" → Run workflow. The new release now has **MyFamilyHQ.aab** next to the APK.

## Each release
Every build on `main` attaches a signed `MyFamilyHQ.aab` with a higher version code. Upload it in
Play Console → Test and release → Internal testing → Create new release.
Most planner changes don't need a new build: the app always opens the live page.

## Store graphics
In `play/`: `icon-512.png` (app icon) and `feature-graphic-1024x500.png`. Phone screenshots: take 2–4
screenshots of the planner on your phone (they show real family data, so they're not stored in this public repo).

Package name: `ky.martinyoun.familyhq` (permanent once uploaded). Target SDK: 36 (Android 16).
