# Image Duplicate Finder

A minimal, forensic-friendly Python tool for detecting duplicate images
inside a folder. Uses a two-stage pipeline:

1. File size grouping (fast pre-filter)
2. Hashing:
   - fast → MD5 (exact duplicates)
   - phash → perceptual hashing (similar images)

Optionally moves duplicates into a to_delete/ folder without deleting anything.

---

## Features

- Recursive folder scanning  
- Detects only real image files  
- Fast pre-filter based on file size  
- Exact or perceptual hashing  
- Non-destructive duplicate handling  
- Clean CLI interface  

---

## Installation

```bash
pip install pillow imagehash
```

---

## Show help

```bash
python3 imgdups.py --help
```

---

## Fast hashing (MD5)

```bash
python3 imgdups.py --path /path/to/folder --mode fast
```

---

## Perceptual hashing

```bash
python3 imgdups.py --path /path/to/folder --mode phash
```

---

## Move duplicates to to_delete/

```bash
python3 imgdups.py --path ./photos --mode fast --action move
```

---

## Notes

- Perceptual hashing requires Pillow + imagehash  
- No files are ever deleted  
- Duplicate groups keep the first file and move the rest  
- Only real image files are scanned  

---

## License

MIT License — see LICENSE

---

## Changelog

See CHANGELOG.md
