# clean-folder-cli

A lightweight, zero-dependency Python CLI tool that automatically organizes cluttered directories (such as `Downloads` or `Desktop`) into clean, categorized subdirectories based on file extensions.

## Features
- **Zero external dependencies:** Uses only Python's built-in standard library (`os`, `shutil`, `pathlib`, `argparse`).
- **Dry-run mode:** Preview file movements safely before modifying your filesystem.
- **Smart categorization:** Automatically sorts Images, Documents, Videos, Audio, Archives, Installers, Code, and Others.
- **Cross-platform:** Works seamlessly on Windows, macOS, and Linux.

## Usage

```bash
# Preview changes in your Downloads folder without moving files
python organizer.py ~/Downloads --dry-run

# Organize your Downloads folder
python organizer.py ~/Downloads
