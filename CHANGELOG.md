# Changelog

## [1.1.0] - 2026-12-07
### Added
- Portfolio-ready documentation: `README.md` (EN) and `README.id.md` (ID)
- `sample_data/sample_detections.csv` and `assets/object_distribution.png` as example output
- Unit tests for the class filter, object counter and database init (`tests/`)
- `LICENSE` (MIT), `.gitattributes`, pinned minimum versions in `requirements.txt`

### Fixed
- Fresh clone no longer fails with `no such table: detections`: all dashboard pages now create the database table on startup (`init_database()`)

### Changed
- Renamed `app_backup.py` to `app_opencv.py` (standalone OpenCV window version)

## [1.0.0] - 2026-08-22
### Added
- Real-time webcam detection with YOLOv8n
- SQLite detection history, evidence screenshots, live object counter
- Multi-page Streamlit dashboard (Live Detection, Analytics, History, Settings)
