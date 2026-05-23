# Playing Ryzom Core on Android

This guide will help you build and run Ryzom Core on your Android device (e.g., Realme Note 50).

## Prerequisites

1.  **Android Studio** (on a PC) or **Termux/Cxxdroid** (on Android).
2.  **3-5GB of free space** for game assets.
3.  **Android NDK** (Native Development Kit).

## Step 1: Prepare the Assets

The repository contains the source code, but not the heavy 3D assets.
1.  Run the `setup_assets.py` script to get the download link.
2.  Download the assets (approx 3GB).
3.  Extract them into `ryzom/client/data/`.

## Step 2: Building the Game

### Using Android Studio (Recommended)
1.  Open Android Studio.
2.  Select "Open an existing project".
3.  Navigate to `ryzom/client/android/` and click OK.
4.  Wait for Gradle to sync.
5.  Connect your Realme Note 50 via USB (enable Developer Options and USB Debugging).
6.  Click the "Run" button.

### Using Cxxdroid / Manual Build
Ryzom Core is a massive project. Building it on a mobile device via Cxxdroid is extremely difficult due to memory limits and complex dependencies. It is strongly recommended to build it on a PC and then install the APK.

## Step 3: Running the Server
To play alone, you need a local server.
1.  The Android version is primarily for the **Client**.
2.  You should run the Ryzom Server on a PC or a Linux VPS.
3.  Configure your `client.cfg` on Android to point to your server's IP address.

## Troubleshooting
- **Black Screen:** Ensure assets are correctly placed in the data folder.
- **Crash on Start:** Check if your device supports OpenGL ES 3.0.
- **Low FPS:** Ryzom Core is a desktop-class engine; performance on entry-level mobile devices may vary.
