# Game Helper

A large Game Helper widget for CoreBAR. Tapping the tile unfolds the guide in the bar. Choose a color, district, location and key for its equipment and room contents. Fold or swipe down to return. The tile shows Game running during a detected, enabled game session. Between sessions the tile shows “No game detected” and an Open guide shortcut.

## Setup

1. Install Game Helper from UltraBar Store in Studio 0.52.95 or later on Windows or Ubuntu. Place the widget on Core. This single package includes the desktop activity rules, settings, Core app and guide widget.
2. Select the card and choose which games Studio may detect. All games start disabled. Choose **Deploy to Core** to install and apply the settings. Keep Studio connected for detection. You can always open the guide manually.
3. For enabled games, Studio compares local executable names every five seconds. On Proton, detection requires the game process to expose the supported name. Core receives a setting key and a running flag. When status updates stop, the active session expires after 30 seconds.

If upgrading from a version that used a separate desktop monitor, stop the old helper and remove its login entry to avoid duplicate updates. On Windows this is **UltraBar Game Helper** in Startup and GameHelperMonitor in Task Manager. On Ubuntu remove the old autostart entry at `~/.config/autostart/ultrabar-game-helper.desktop` and sign out. No second installer is needed. Existing game preferences and the widget ID are retained.

## ROB RUN guides

The catalog includes 13 room keys, 14 safe keys, four keycards and two ID cards. It also covers the Master Key, Yacht Key and both states of Deposit Box Keys. Choose a rarity group, district and building. A square map on the right marks the building. Tap to replay the slow zoom from all of Looty Bay. Multiple locks in one building share a pin. The key detail identifies the room or safe. Player bases and Fence trades have no unique building, and the full deposit set is exchanged outside the city at Lenny's Motel.

Room contents and drill counts are from the [room guide](https://robrunwiki.com/en/guides/keys/). Locations and item types were checked against the [key directory](https://robrun-game.com/guides/keys), [item tables](https://robrun.wiki/systems/keys/) and [deposit set reference](https://robrungame.com/items/deposit-box-keys-deposit-box-1-cumulative/). The original schematic uses building positions from the [Looty Bay map](https://www.robrun.space/map/). Values are approximate base Fence offers. Sources checked 7 December 2026. Game artwork belongs to its respective owners.

## Permissions and removal

The Core APK requests zero Android permissions. Guide data is packaged offline. The activity receiver requires Android's DUMP permission from the sender and rechecks the game's enabled setting. Studio does not send process lists, paths, command lines or screen contents.

To stop detection, disable the game setting and deploy. To remove the app, remove the card and its Background apps entry and deploy before uninstalling it through the device's app manager.

## Build

Run `python build.py` with a JDK, Node.js, Android build tools, `ANDROID_BUILD_TOOLS`, `ANDROID_PLATFORM_JAR`, `GAME_HELPER_KEYSTORE` and `GAME_HELPER_KEY_PASSWORD`. The output is a signed APK with the desktop rules in `assets/studio-desktop.json`. The older companion scripts are retained for legacy versions only. Physical CoreBAR and Proton gameplay have not been tested for this release.

Game Helper pauses the automatic Flip Clock HD screensaver (1.2.3 or later) while an enabled game is running. Tap a location map to widen it and zoom to the pin.
