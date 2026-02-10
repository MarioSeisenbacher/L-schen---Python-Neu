
#!/usr/bin/env python3
"""Find images in the current folder and its subfolders, copy them
into a new folder inside the current folder and number them sequentially.
"""

import os
import shutil
import argparse

IMAGE_EXTS = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tif', '.tiff', '.webp', '.svg', '.heic', '.ico'}


def find_images(root, skip_path=None, exts=IMAGE_EXTS):
	images = []
	root_abs = os.path.abspath(root)
	skip_abs = os.path.abspath(skip_path) if skip_path else None
	for dirpath, dirs, files in os.walk(root_abs):
		if skip_abs and os.path.commonpath([os.path.abspath(dirpath), skip_abs]) == skip_abs:
			continue
		for name in files:
			ext = os.path.splitext(name)[1].lower()
			if ext in exts:
				images.append(os.path.join(dirpath, name))
	images.sort()
	return images

def make_unique_dest(root, name):
	dest = os.path.join(root, name)
	if not os.path.exists(dest):
		os.makedirs(dest)
		return dest
	i = 1
	while True:
		candidate = f"{dest}_{i}"
		if not os.path.exists(candidate):
			os.makedirs(candidate)
			return candidate
		i += 1


def copy_and_number(files, dest):
	if not files:
		return 0
	digits = len(str(len(files)))
	for idx, src in enumerate(files, start=1):
		_, ext = os.path.splitext(src)
		dst_name = f"{idx:0{digits}d}{ext}"
		dst_path = os.path.join(dest, dst_name)
		shutil.copy2(src, dst_path)
	return len(files)


def parse_args():
	p = argparse.ArgumentParser(description='Collect and number image files')
	p.add_argument('--src', '-s', default='.', help='Source folder (default: current folder)')
	p.add_argument('--dest', '-d', default='collected_images', help='Destination folder name inside source')
	p.add_argument('--dry-run', action='store_true', help='List found images but do not copy')
	return p.parse_args()


def main():
	args = parse_args()
	src = os.path.abspath(args.src)
	dest = make_unique_dest(src, args.dest)
	images = find_images(src, skip_path=dest)
	if not images:
		print(f"No images found in {src}")
		return
	print(f"Found {len(images)} images. Destination: {dest}")
	if args.dry_run:
		for pth in images:
			print(pth)
		return
	count = copy_and_number(images, dest)
	print(f"Copied {count} images into {dest}")


if __name__ == '__main__':
	main()



