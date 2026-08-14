import struct
import sys
import os

def get_mp4_codec(filepath):
    try:
        with open(filepath, 'rb') as f:
            data = f.read(1024)
            if b'hev1' in data or b'hvc1' in data:
                return 'HEVC (H.265)'
            elif b'avc1' in data:
                return 'H.264 (AVC)'
            else:
                return 'Unknown/Other'
    except Exception as e:
        return str(e)

assets_dir = r"C:\Users\Govardhan\Documents\GitHub\myagencyweb\assets"
for file in os.listdir(assets_dir):
    if file.endswith('.mp4'):
        codec = get_mp4_codec(os.path.join(assets_dir, file))
        print(f"{file}: {codec}")
