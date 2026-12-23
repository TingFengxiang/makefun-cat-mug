"""Publish the pre-rendered cat and mug entry for judging."""

from pathlib import Path
from shutil import copyfile


ENTRY_NAME = "entry.png"
JUDGED_IMAGE = Path("/output") / ENTRY_NAME


def source_image() -> Path:
    """Locate the bundled image independently of the working directory."""
    return Path(__file__).resolve().with_name(ENTRY_NAME)


def publish_image(source: Path, destination: Path) -> None:
    """Copy the PNG and verify the bytes written to the judging path."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    copyfile(source, destination)
    verify_copy(source, destination)


def verify_copy(source: Path, destination: Path) -> None:
    """Reject a partial or altered copy of the bundled image."""
    if destination.read_bytes() != source.read_bytes():
        raise OSError(f"Published image {destination} differs from {source}")


def main() -> None:
    """Publish the bundled image at the competition's required path."""
    publish_image(source_image(), JUDGED_IMAGE)


if __name__ == "__main__":
    main()
