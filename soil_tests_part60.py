# === Stage 60: Тесты импорта и экспорта ===
# Project: SoilTests
import json
import csv
import io


def load_json(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def dump_json(data, path):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def load_csv(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def dump_csv(rows, path):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def json_roundtrip(obj):
    text = json.dumps(obj, indent=2, ensure_ascii=False)
    parsed = json.loads(text)
    assert parsed == obj


def csv_roundtrip(rows):
    text = io.StringIO()
    writer = csv.DictWriter(text, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)
    text.seek(0)
    parsed = list(csv.DictReader(text))
    assert parsed == rows


def read_text(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def write_text(path, content):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
