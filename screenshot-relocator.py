from pathlib import Path

INSTANCES_DIR = Path(__file__).absolute().parent


def main():
    for directory in INSTANCES_DIR.iterdir():
        if directory.is_dir():
            print(f"Hello, world from {dir}")


if __name__ == "__main__":
    main()

"""
PSEUDOCODE:

main:
set target to return of locate_pictures_dir() 
# later addition, termporary is ~/Pictures/minecraft-screenshots/

for each instance in INSTANCES_DIR.iterdir():
    check if not instance.cfg exists:
        continue
    check if not screenshots folders exist:
        continue

    for each file in instance/minecraft/screenshot.iterdir():
        if is file and png:
            move_screenshot(file, target)

move_screenshot(screenshot, target):
    get screenshot
    if screenshot.name exists on target:
        reename name(N)
    mv screenshot

locate_pictures_dir():
check windows or linux
if windows:
    target = get_library_windows()
elif linux:
    target = get_library_linux()
else:
    target fallback will use INSTANCES_DIR/moved_screenshots
    
"""
