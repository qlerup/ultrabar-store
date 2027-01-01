# Soundboard for UltraBar X

Tap the compact card to open eight pads per page across five CoreBAR slots. Tap a pad to start or replace a clip. Stop ends the clip and keeps your microphone live. Swipe down to fold the card.

![Expanded layout with example labels](https://raw.githubusercontent.com/qlerup/ultrabar-soundboard/v1.1.1/preview.png)

## Setup

1. Use [Studio 0.53.3 or later](https://github.com/qlerup/ultrabar-studio/releases) with a root-enabled CB01 running LineOS 1.0.9. On Windows, the first time you open Mixer without CABLE Input, Soundboard requests the official [VB-CABLE](https://vb-audio.com/Cable/) setup from VB-Audio. This driver is donationware. Studio verifies the download and asks Windows to open the installer. Approve the Windows administrator prompt, click **Install Driver** and restart Windows. If you cancel, use **Open VB-CABLE setup** to retry. If offered driver removal, cancel and check Windows audio devices. Leave your normal Windows playback device on your headphones.
2. Install Soundboard from the Store. For early testing, extract Soundboard-1.1.1.zip and use **Install from folder** in Studio. Local and Store packages have separate identities.
3. Drag Soundboard onto CoreBAR and select it. Under **Mixer**, choose **CABLE Input** as the destination and optionally select your physical microphone. Choose your headphones to hear clips locally without voice monitoring. On Ubuntu use a configured virtual sink and its monitor source instead of VB-CABLE.
4. Under **Sounds**, choose a folder. Search and drag MP3 or WAV files to the card, or click a file to add it. Studio streams mono and stereo MP3 and WAV files from the folder, including tracks longer than a minute. A mint fill moves across the playing pad. Stop or play another sound to clear it. There is no fixed clip count. Use **Expand board** to reorder pads, rename them or create groups. Drop sounds on a group title to move them inside. Click the title to enter and drop on Home to move a sound out. Removing a group returns its sounds to the main board. On Core, swipe left for the next page or right for the previous page, including inside groups. You can also tap Prev or Next. Tap Home to leave a group. [Download the synthetic Big Burp sample](https://github.com/qlerup/ultrabar-soundboard/releases/download/v1.1.1/Big-Burp.mp3) for an optional test. Use **Colors** to customize the card. Save and Deploy.
5. Keep Studio connected. In your chat program select **CABLE Output** as microphone. Start at low clip volume. Speech filters, automatic gain and push-to-talk may affect what others hear.

## Privacy and removal

The optional microphone starts routing after deployment while Studio is connected, even with the card folded or another profile selected. To disable it, set Microphone to Off and deploy again, or exit Studio completely. Muting the physical microphone alone does not mute clips. Select your normal microphone in chat when finished.

Studio keeps the board and folder paths locally. The profile holds a reference. Existing imported clips still use the local cache. New files are played directly, so keep them in place and keep external drives available. No audio files are sent to Core. Core sends pad selections to Studio. No Android permissions, separate player or cloud service are required. Remove the card, deploy, then uninstall the package. Removing a pad does not delete cached files. Cards on the same destination share voice and monitor settings.

## Source and verification

Run python layout.py to regenerate widget.json. Run python preview.py with Pillow and the Studio workspace on PYTHONPATH to validate and render the artwork. Studio owns the generic audio implementation and offline tests in workspace/test_audio.py. The widget declares the driver provider, automatic first-open policy, retry action and instructions in program.pc.audio.setup. No driver is bundled. The widget defines the controls, settings, gains, colors, hit regions and layout. The sample is synthetic and separate from the widget.

The package was checked with the Studio renderer and simulated audio devices. Physical Core, VB-CABLE and chat playback remain unverified.
