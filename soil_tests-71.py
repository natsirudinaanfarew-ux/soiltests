# === Stage 71: Версия и список изменений ===
# Project: SoilTests
VERSION = "1.0.0"

CHANGELOG = [
    ("1.0.0", "Initial release with plot and sample management"),
    ("0.9.0", "Added pH analysis module"),
    ("0.8.0", "Added fertilizer recommendations"),
    ("0.7.0", "Added soil area calculations"),
    ("0.6.0", "Added sample date tracking"),
    ("0.5.0", "Added soil type classification"),
    ("0.4.0", "Added plot naming"),
    ("0.3.0", "Added basic data models"),
    ("0.2.0", "Added project structure"),
    ("0.1.0", "Project scaffold"),
]


def print_version() -> None:
    print(f"SoilTests version: {VERSION}")


def print_changelog() -> None:
    print(f"SoilTests {VERSION} - Change Log")
    print("=" * 35)
    for version, description in CHANGELOG:
        print(f"{version}: {description}")
    print("=" * 35)


def show_project_info() -> None:
    print_version()
    print_changelog()


if __name__ == "__main__":
    show_project_info()
