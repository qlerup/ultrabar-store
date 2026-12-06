# Photo Slideshow for UltraBar

Place Photo Slideshow on a CB01 Core home screen in UltraBar Studio 0.52.84 or later. Open the placed widget's settings, choose Photos, select local JPEG, PNG or WebP files, then deploy. Add more photos or remove individual pictures from the list and deploy again.

Each card has its own album. Select up to 30 pictures per card and up to 30 distinct pictures across all profiles on one Core. Pictures play in order at six-second intervals. A single picture stays on screen. An empty card is black. Both large and small cards are supported on LineOS 1.0.9.

Keep Studio running and connected for continuous playback. Albums stay on the PC. Studio streams center-cropped 260 by 240 JPEGs of at most 24 KiB each. Core keeps four compressed pictures in RAM and writes no photos to device storage. For one visible slideshow the buffer holds the previous picture, the current one and the next two. Multiple visible slideshows share the same four slots. If Studio disconnects, Core can show the buffered pictures and then holds the last available frame until streaming resumes.

The widget is a declarative package in widget.json and requires no build step.
