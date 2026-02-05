#!/usr/local/bin/python3.14
"""
Image Duplicate Finder
----------------------

A minimal, forensic-friendly tool for detecting duplicate images.
Uses a two-stage pipeline:
1. File size grouping (fast pre-filter)
2. Hashing (MD5 or perceptual hash)

Optionally moves duplicates into a "to_delete/" folder.
"""

import os
import argparse
import hashlib
import shutil
from PIL import Image
import imagehash

TO_DELETE_FOLDER = "to_delete"


def is_image_file(path):
    """
    Returns True if the path is image file
    """
    try:
        with Image.open(path) as img:
            img.verify()
        return True
    except Exception:
        return False


def file_hash(path, algo="md5"):
    """
    Compute a fast cryptographic hash (MD5 by default).
    Reads the entire file into memory.
    """
    h = hashlib.new(algo)
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def perceptual_hash(path):
    """
    Compute a perceptual hash (pHash).
    Detects visually similar images.
    """
    img = Image.open(path)
    return str(imagehash.phash(img))


def scan_folder(folder):
    """
    Recursively yield image file paths using os.walk.
    Only returns files that are real images.
    """
    for root, _dirs, files in os.walk(folder):
        for name in files:
            full = os.path.join(root, name)
            if is_image_file(full):
                yield full


def find_duplicates(folder, mode):
    """
    Detect duplicate images using:
    1. File size grouping
    2. Hashing (MD5 or perceptual)
    """
    size_groups = {}

    # Stage 1: group by file size
    for path in scan_folder(folder):
        size = os.path.getsize(path)
        size_groups.setdefault(size, []).append(path)

    duplicates = []

    # Stage 2: hash inside each size group
    for size, files in size_groups.items():
        if len(files) < 2:
            continue

        hash_map = {}

        for f in files:
            try:
                if mode == "fast":
                    h = file_hash(f, "md5")
                else:
                    h = perceptual_hash(f)
            except Exception as e:
                print(f"Skipping {f}: {e}")
                continue

            hash_map.setdefault(h, []).append(f)

        for h, group in hash_map.items():
            if len(group) > 1:
                duplicates.append(group)

    return duplicates


def move_duplicates(dups, base_folder):
    """
    Move duplicate files (except the first in each group)
    into a 'to_delete/' folder. Never deletes anything.
    """
    target = os.path.join(base_folder, TO_DELETE_FOLDER)
    os.makedirs(target, exist_ok=True)

    for group in dups:
        originals = group[1:]  # keep the first file
        for f in originals:
            dest = os.path.join(target, os.path.basename(f))

            # Avoid overwriting existing files
            counter = 1
            base, ext = os.path.splitext(dest)
            while os.path.exists(dest):
                dest = f"{base}_{counter}{ext}"
                counter += 1

            shutil.move(f, dest)


def main():
    parser = argparse.ArgumentParser(
        description="Find duplicate images inside a folder.",
        add_help=False,
    )

    parser.add_argument(
        "--path",
        required=True,
        help="Folder to scan recursively",
    )

    parser.add_argument(
        "--mode",
        choices=["fast", "phash"],
        default="fast",
        help="Hash mode: fast=MD5 (default), phash=perceptual hash",
    )

    parser.add_argument(
        "--action",
        choices=["none", "move"],
        default="none",
        help=f"Action: none=report only, move=relocate duplicates to {TO_DELETE_FOLDER}/",
    )

    parser.add_argument(
        "-h",
        "--help",
        action="help",
        help="Show this help message and exit",
    )

    args = parser.parse_args()

    dups = find_duplicates(args.path, args.mode)

    if not dups:
        print("No duplicates found.")
        return

    total = sum(len(g) - 1 for g in dups)
    print(f"Found {total} duplicates in {len(dups)} groups.")

    if args.action == "move":
        move_duplicates(dups, args.path)
        print(f"Duplicates moved to '{TO_DELETE_FOLDER}/'")
    else:
        for group in dups:
            for name in group:
                print(name)
            print()
        print("Run with --action move to relocate duplicates.")


if __name__ == "__main__":
    main()
