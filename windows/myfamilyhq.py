"""MyFamilyHQ for Windows.

Opens the live MY (MartinYoun) Family HQ planner in its own app window
(no tabs, no address bar), using Chrome or Edge in "app" mode. Because it uses
the browser's normal profile, the claude.ai sign-in is shared, changes save to
the live planner, and Email updates keep working. Nothing needs rebuilding when
the planner itself is updated -- only if its link changes.

Built into MyFamilyHQ.exe by .github/workflows/build-windows.yml (PyInstaller).
"""

import os
import shutil
import subprocess
import sys
import webbrowser

APP_URL = "https://claude.ai/artifact/2XSuD9XkUpP1VTiaZNcqR2"
APP_NAME = "MyFamilyHQ"
WINDOW_SIZE = "1400,900"


def _candidates():
    """Browsers that support --app windows, most likely to be signed in first."""
    pf = os.environ.get("ProgramFiles", r"C:\Program Files")
    pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
    local = os.environ.get("LOCALAPPDATA", "")
    paths = [
        os.path.join(pf, r"Google\Chrome\Application\chrome.exe"),
        os.path.join(pf86, r"Google\Chrome\Application\chrome.exe"),
        os.path.join(local, r"Google\Chrome\Application\chrome.exe"),
        os.path.join(pf86, r"Microsoft\Edge\Application\msedge.exe"),
        os.path.join(pf, r"Microsoft\Edge\Application\msedge.exe"),
    ]
    for name in ("chrome", "msedge"):
        found = shutil.which(name)
        if found:
            paths.append(found)
    return paths


def find_browser():
    for path in _candidates():
        if path and os.path.isfile(path):
            return path
    return None


def show_error(message):
    if sys.platform == "win32":
        import ctypes

        ctypes.windll.user32.MessageBoxW(None, message, APP_NAME, 0x10)
    else:
        print(message, file=sys.stderr)


def main():
    url = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].startswith("https://") else APP_URL
    browser = find_browser()
    if browser:
        try:
            subprocess.Popen(
                [browser, f"--app={url}", f"--window-size={WINDOW_SIZE}"],
                close_fds=True,
                creationflags=getattr(subprocess, "DETACHED_PROCESS", 0),
            )
            return 0
        except OSError:
            pass
    # No Chrome/Edge found (rare on Windows): fall back to the default browser.
    if webbrowser.open(url):
        return 0
    show_error(
        "Couldn't open the Family HQ.\n\n"
        "Install Google Chrome or Microsoft Edge, or open this link:\n" + url
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
