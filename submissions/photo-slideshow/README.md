# Photo Slideshow for UltraBarX

Install Photo Slideshow in UltraBar Studio 0.52.95 or later on Windows or Ubuntu. Place a large or small card on a CB01 Core home screen running LineOS 1.0.9. Open **Album** and add JPEG, PNG or WebP photos from your computer. Each card has its own album. You can choose up to 30 pictures per card and 30 distinct pictures across all profiles on one Core.

**Playback** starts with a smooth 0.8-second crossfade every six seconds. Choose **Slide left** for a horizontal transition or **Instant** for a hard cut. Adjust the interval from 3 to 300 seconds, play in reverse, fill the card with a center crop or fit the entire photo with black borders. Changing playback order leaves the saved list intact. The preview follows these settings and respects reduced motion on the desktop.

Choose **Deploy to Core** after installing or updating. Existing albums keep their photos and gain the default transition. One picture stays still. An empty album stays black. Core keeps the current picture visible until it has decoded the next one.

Keep Studio running and connected for continuous playback. Albums stay on the PC. The package defines the picker, image processing, ordering, timing and animation tracks in widget.json. Studio streams 260 by 240 JPEGs of at most 24 KiB each. Visible cards share four compressed slots in RAM. During a transition a card also retains its previous decoded frame. No album files are written to Core. If Studio disconnects, Core can play buffered pictures, then holds the last available frame until streaming resumes.

Remove a card in Studio and deploy again to remove it from Core. The package uses the declarative program API and requires no build step.
