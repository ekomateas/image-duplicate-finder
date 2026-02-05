# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),  
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
Dates use ISO‑8601 format (YYYY‑MM‑DD).

---

## [1.0.0] - 2026-02-05
### Added
- Initial public release of `imgdups`.
- Recursive folder scanning using `os.walk`.
- Real image detection using Pillow (`img.verify()`), compatible with Python 3.14+.
- Two‑stage duplicate detection:
  - File size grouping (fast pre-filter)
  - Hashing (MD5 or perceptual hash)
- Perceptual hashing via `imagehash.phash`.
- Non-destructive duplicate handling:
  - Reports duplicates
  - Optional relocation to `to_delete/`
- Automatic filename sanitization and collision‑safe renaming.
- Clean CLI interface with:
  - `--path`
  - `--mode fast|phash`
  - `--action none|move`
  - `--help`


### Notes
- Requires Pillow and imagehash.
- Designed for deterministic, reproducible duplicate detection.
- Never deletes files; only moves duplicates when requested.

