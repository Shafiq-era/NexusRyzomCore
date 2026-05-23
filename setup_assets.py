import sys
import os
import urllib.request
import subprocess

ASSETS_URL = "https://cdn.ryzom.dev/pub/assets/ryzomcore_graphics-rev5.7z"

def download_assets():
    print("--- Ryzom Core Asset Downloader ---")
    print("This script will help you download the required game assets (approx 3GB).")
    print(f"URL: {ASSETS_URL}")

    confirm = input("Would you like to start the download? (y/n): ")
    if confirm.lower() != 'y':
        print("Download skipped. Please download the assets manually.")
        return

    dest = "ryzom_assets.7z"
    try:
        print(f"Downloading to {dest}...")
        urllib.request.urlretrieve(ASSETS_URL, dest)
        print("Download successful!")

        print("\nNOTE: These assets are compressed in .7z format.")
        print("On Android (Termux), install p7zip: 'pkg install p7zip'")
        print("To extract: '7z x ryzom_assets.7z -oryzom/client/data/'")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    download_assets()
