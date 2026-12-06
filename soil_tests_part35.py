# === Stage 35: Ротация резервных копий ===
# Project: SoilTests
"""Rotating backups for the SoilTests data file.

Keeps only the last N backups of the data file, deleting older ones.
Pure standard library, self-contained module.
"""

import os
import shutil
import time


def build_backup_path(data_file, index):
    """Return the full path for the backup with the given index.

    Backups are named like '<data_file>.backup.<index>'.
    The index is zero-padded so that lexicographic sorting matches
    chronological order.
    """
    base, _ = os.path.splitext(data_file)
    padded = str(index).zfill(4)
    return f"{base}.backup.{padded}"


def collect_backups(data_file):
    """Return existing backup paths sorted by index (oldest first)."""
    backups = []
    directory = os.path.dirname(os.path.abspath(data_file))
    pattern = f"{os.path.splitext(data_file)[0]}.backup.*"
    for name in os.listdir(directory):
        if not name.endswith(".backup"):
            continue
        text = name[len(data_file) + 1:]  # strip 'data_file.' prefix
        if not text.isdigit():
            continue
        backups.append((int(text), os.path.join(directory, name)))
    backups.sort(key=lambda item: item[0])
    return backups


def rotate_backups(data_file, keep):
    """Ensure at most `keep` backups exist.

    Deletes the oldest backups when the number of existing backups
    exceeds `keep`. Returns the number of backups that remain.
    """
    if keep < 1:
        raise ValueError("keep must be at least 1")

    backups = collect_backups(data_file)
    removed = len(backups) - keep
    if removed <= 0:
        return len(backups)

    for _, path in backups[:removed]:
        try:
            os.remove(path)
        except OSError:
            continue

    return len(backups)


def save_backup(data_file, backup_dir, keep):
    """Create a timestamped backup of `data_file` in `backup_dir`.

    Rotates old backups after creating the new one so that only the
    most recent `keep` backups are retained. Returns the path to the
    backup that was just created.
    """
    if not os.path.exists(data_file):
        raise FileNotFoundError(f"data file not found: {data_file}")

    os.makedirs(backup_dir, exist_ok=True)
    timestamp = time.strftime("%Y%m%d%H%M%S")
    new_backup = build_backup_path(data_file, timestamp)
    shutil.copy2(data_file, os.path.join(backup_dir, new_backup))

    rotate_backups(os.path.join(backup_dir, new_backup), keep)
    return os.path.join(backup_dir, new_backup)
