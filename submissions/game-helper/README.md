# Game Helper

A large ROB RUN widget for CoreBAR. Tapping the tile unfolds the guide in the bar. Choose a color, district, location and key for its equipment and room contents. Fold or swipe down to return. The tile shows Game running during a detected, enabled game session. Between sessions it shows the artwork and title.

## Setup

1. Install Game Helper from UltraBar Store in Studio 0.52.87 or later, place the large widget and deploy. Replace the old Game Helper app shortcut when upgrading a profile created before this version.
2. For automatic display, install the matching [desktop monitor from the release](https://github.com/qlerup/ultrabar-game-helper/releases/latest) on the same PC and under the same user as Studio. Windows users extract the Windows ZIP and run `install-windows.ps1` in PowerShell. Ubuntu users extract the Linux ZIP and run `sh install-linux.sh` from its folder. Ubuntu requires Python 3 and adb (included as a Studio package dependency).
3. Open Game Helper settings in Studio, enable the supported games you want and apply the changes to Core. All games start disabled.
4. The monitor starts immediately and at desktop login. Every five seconds it checks supported process names. It also picks up an already-running game and retries when the selected CoreBAR is offline. Leaving the guide on Core does not reopen it repeatedly during the same game session.

Select keys manually. Automatic display requires the monitor and a reachable, authorized CoreBAR. If multiple supported games are open, the monitor keeps the current game while it is running. On Proton, detection requires the game process to expose its supported executable name.

## ROB RUN guides

The six Room Keys cover the Downtown Gas Station (left room), Reef Hotel, Downtown Gun Shop, Downtown Pharmacy and the Downtown and Sunny Beach Convenience Stores. Prices are approximate inventory values. Counts apply to the selected room. Pack one Mini Drill per large safe and optionally a USB Hacking Tool for its computer. Game updates can change room contents.

Sources: [room-by-room key data](https://robrunwiki.com/en/guides/keys/), [Downtown and Sunny Beach location mapping](https://robrunstatus.com/guides/keys), [Gas Station walkthrough](https://tposegaming.com/rob-run-station/). Independent community app. The ROB RUN card uses its game icon from Steam (app 4262460). The game artwork belongs to its respective owners.

## Permissions and removal

The Core APK requests zero Android permissions. Guide data is packaged offline. The monitor compares process names locally and sends only the selected game ID to Game Helper on the CoreBAR saved in Studio. It does not inspect inventory, game memory or screenshots.

Remove the Core app through the normal device app management flow. On Windows, remove the **UltraBar Game Helper** login entry, exit GameHelperMonitor and remove its folder under LocalAppData. On Linux, remove the autostart entry `ultrabar-game-helper.desktop` and the installed monitor folder `~/.local/share/ultrabar-game-helper`, then sign out. Re-run the installer from a later desktop release to update the monitor. On Linux, log out and back in after upgrading an already running monitor.

## Build

Run `python build.py` with a JDK, Android build tools, `ANDROID_BUILD_TOOLS`, `ANDROID_PLATFORM_JAR`, `GAME_HELPER_KEYSTORE` and `GAME_HELPER_KEY_PASSWORD`. The output is a signed APK. Windows monitor builds use PyInstaller with `--onefile --windowed --name GameHelperMonitor --add-data "assets/studio-games.json;assets" companion.py`. The Linux monitor uses only the Python standard library. Physical CoreBAR launch and Proton gameplay have not been tested for this release.
