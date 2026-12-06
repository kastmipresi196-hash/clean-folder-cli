
import os
import shutil
import argparse
from pathlib import Path

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".csv", ".pptx", ".md"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Installers": [".exe", ".msi", ".dmg", ".pkg", ".deb", ".apk"],
    "Code": [".py", ".js", ".html", ".css", ".json", ".sql", ".sh"],
}


def organize_folder(target_dir: Path, dry_run: bool = False) -> None:
    if not target_dir.exists() or not target_dir.is_dir():
        print(f"Error: '{target_dir}' is not a valid directory.")
        return

    moved_count = 0

    for item in target_dir.iterdir():
        if item.is_dir() or item.name.startswith("."):
            continue

        ext = item.suffix.lower()
        destination_folder = "Others"

        for category, extensions in CATEGORIES.items():
            if ext in extensions:
                destination_folder = category
                break

        dest_dir = target_dir / destination_folder
        dest_path = dest_dir / item.name

        if dry_run:
            print(f"[DRY-RUN] Would move: {item.name} -> {destination_folder}/")
        else:
            dest_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(dest_path))
            print(f"Moved: {item.name} -> {destination_folder}/")

        moved_count += 1

    print(f"\nDone! {moved_count} file(s) processed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Organize cluttered directories automatically by file extension."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Target directory path (defaults to current folder)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving any files",
    )
    args = parser.parse_args()
    organize_folder(Path(args.path).resolve(), dry_run=args.dry_run)
