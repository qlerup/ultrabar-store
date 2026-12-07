# Game Helper

A large Game Helper widget for CoreBAR. Tapping the tile unfolds the guide in the bar. Choose a color, district, location and key for its equipment and room contents. Fold or swipe down to return. The tile shows Game running during a detected, enabled game session. Between sessions the tile shows “No game detected” and an Open guide shortcut.

## Setup

1. Install Game Helper from UltraBar Store in Studio 0.52.90 or later, place the large widget and deploy. Replace the old Game Helper app shortcut when upgrading a profile created before this version.
2. For automatic display, install the matching [desktop monitor from the release](https://github.com/qlerup/ultrabar-game-helper/releases/latest) on the same PC and under the same user as Studio. Windows users extract the Windows ZIP and run `install-windows.ps1` in PowerShell. Ubuntu users extract the Linux ZIP and run `sh install-linux.sh` from its folder. Ubuntu requires Python 3 and adb (included as a Studio package dependency).
3. Open Game Helper settings in Studio, enable the supported games you want and apply the changes to Core. All games start disabled.
4. The monitor starts immediately and at desktop login. Every five seconds it checks supported process names. It also picks up an already-running game and retries when the selected CoreBAR is offline. Leaving the guide on Core does not reopen it repeatedly during the same game session.

Select keys manually. Automatic display requires the monitor and a reachable, authorized CoreBAR. If multiple supported games are open, the monitor keeps the current game while it is running. On Proton, detection requires the game process to expose its supported executable name.

## ROB RUN guides

The catalog includes 13 room keys, 14 safe keys, four keycards and two ID cards. It also covers the Master Key, Yacht Key and both states of Deposit Box Keys. Choose a rarity group, district and building. A square map on the right marks the building. Tap to replay the slow zoom from all of Looty Bay. Multiple locks in one building share a pin. The key detail identifies the room or safe. Player bases and Fence trades have no unique building, and the full deposit set is exchanged outside the city at Lenny's Motel.

Room contents and drill counts are from the [room guide](https://robrunwiki.com/en/guides/keys/). Locations and item types were checked against the [key directory](https://robrun-game.com/guides/keys), [item tables](https://robrun.wiki/systems/keys/) and [deposit set reference](https://robrungame.com/items/deposit-box-keys-deposit-box-1-cumulative/). The original schematic uses building positions from the [Looty Bay map](https://www.robrun.space/map/). Values are approximate base Fence offers. Sources checked 7 December 2026. Game artwork belongs to its respective owners.

## Permissions and removal

The Core APK requests zero Android permissions. Guide data is packaged offline. The monitor compares process names locally and sends only the selected game ID to Game Helper on the CoreBAR saved in Studio. It does not inspect inventory, game memory or screenshots.

Remove the Core app through the normal device app management flow. On Windows, remove the **UltraBar Game Helper** login entry, exit GameHelperMonitor and remove its folder under LocalAppData. On Linux, remove the autostart entry `ultrabar-game-helper.desktop` and the installed monitor folder `~/.local/share/ultrabar-game-helper`, then sign out. Re-run the installer from a later desktop release to update the monitor. On Linux, log out and back in after upgrading an already running monitor.

## Build

Run `python build.py` with a JDK, Android build tools, `ANDROID_BUILD_TOOLS`, `ANDROID_PLATFORM_JAR`, `GAME_HELPER_KEYSTORE` and `GAME_HELPER_KEY_PASSWORD`. The output is a signed APK. Windows monitor builds use PyInstaller with `--onefile --windowed --name GameHelperMonitor --add-data "assets/studio-games.json;assets" companion.py`. The Linux monitor uses only the Python standard library. Physical CoreBAR launch and Proton gameplay have not been tested for this release.

Game Helper pauses the automatic Flip Clock HD screensaver (1.2.3 or later) while an enabled game is running. Tap a location map to widen it and zoom to the pin.
