import shutil
from pathlib import Path

INSTANCES_DIR = Path(__file__).absolute().parent


def move_screenshot(screenshot: Path, pictures: Path, instance: str) -> None:
    before, _, after = screenshot.stem.rpartition("_")
    if after.isdigit():
        base = before
    else:
        base = screenshot.stem

    target = pictures / screenshot.name
    counter = 2
    while target.exists():
        target = pictures / f"{base}_{counter}{screenshot.suffix}"
        counter += 1

    try:
        shutil.move(screenshot, target)
        if target.name == screenshot.name:
            print(f"[{instance}] moved {screenshot.name}")
        else:
            print(f"[{instance}] moved {screenshot.name} as {target.name}")

    except OSError as e:
        print(f"Could not move {screenshot.name}, {e}")


def main():
    # TODO: Replace pictures_directory hardcoded path to a function that detects os and library
    pictures_directory = Path.home() / "Pictures" / "Minecraft"
    pictures_directory.mkdir(
        parents=True,
        exist_ok=True,
    )
    for instance in sorted(INSTANCES_DIR.iterdir()):
        if not (instance / "instance.cfg").exists():
            continue
        print(f"Found instance {instance.name}.")

        screenshots_dir = instance / "minecraft" / "screenshots"
        if not screenshots_dir.exists():
            print(f"No screenshot folder found in {instance.name}, skipping...")
            continue

        files = list(screenshots_dir.iterdir())

        if not files:
            print(f"Screenshots folder empty in {instance.name}, skipping...")
            continue

        for file in files:
            if file.is_file() and file.suffix == ".png":
                move_screenshot(file, pictures_directory, instance.name)


if __name__ == "__main__":
    main()
