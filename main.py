"""One Image: The Cat Is Innocent - entry program."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_IMAGE = os.path.join(HERE, "01-cat-is-innocent.png")
OUTPUT_DIR = "/output"
OUTPUT_IMAGE = os.path.join(OUTPUT_DIR, "entry.png")


def prepare_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def copy_entry_image():
    shutil.copyfile(SOURCE_IMAGE, OUTPUT_IMAGE)
    return OUTPUT_IMAGE


def main():
    # v2: verified output path before copying the innocent cat.
    prepare_output_dir()
    result = copy_entry_image()
    print(result)


if __name__ == "__main__":
    main()
