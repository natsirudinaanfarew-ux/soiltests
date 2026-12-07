# === Stage 36: Восстановление из копии ===
# Project: SoilTests
import json
import os
from datetime import datetime


class BackupManager:
    """Handles saving and restoring SoilTests state with structure validation."""

    def __init__(self, data, backup_dir="backups"):
        self.data = data
        self.backup_dir = backup_dir
        os.makedirs(backup_dir, exist_ok=True)

    def save(self, filename="soil_tests.json"):
        """Serialize the current data to a JSON backup file."""
        path = os.path.join(self.backup_dir, filename)
        with open(path, "w", encoding="utf-8") as file:
            json.dump(self.data, file, indent=2, ensure_ascii=False)
        return path

    def restore(self, filename="soil_tests.json"):
        """Load a backup file and validate its structure before use."""
        path = os.path.join(self.backup_dir, filename)
        if not os.path.exists(path):
            raise FileNotFoundError(f"Backup file not found: {path}")

        with open(path, "r", encoding="utf-8") as file:
            loaded = json.load(file)

        if not self._validate_structure(loaded):
            raise ValueError("Backup data structure is invalid")

        return loaded

    def _validate_structure(self, loaded):
        """Check that the restored data matches the expected schema."""
        if not isinstance(loaded, dict):
            return False

        if "plots" not in loaded or "samples" not in loaded:
            return False

        for plot in loaded["plots"]:
            if not isinstance(plot, dict):
                return False
            for key in ("name", "area", "soil_type", "sample_date"):
                if key not in plot:
                    return False
            if not isinstance(plot["name"], str) or not plot["name"]:
                return False
            if not isinstance(plot["area"], (int, float)) or plot["area"] <= 0:
                return False
            if not isinstance(plot["soil_type"], str) or not plot["soil_type"]:
                return False
            if not isinstance(plot["sample_date"], str) or not plot["sample_date"]:
                return False

        for sample in loaded["samples"]:
            if not isinstance(sample, dict):
                return False
            for key in ("plot_id", "ph", "fertilizer"):
                if key not in sample:
                    return False
            if not isinstance(sample["plot_id"], str) or not sample["plot_id"]:
                return False
            if not isinstance(sample["ph"], (int, float)) or not (0 <= sample["ph"] <= 14):
                return False
            if not isinstance(sample["fertilizer"], str) or not sample["fertilizer"]:
                return False

        return True
