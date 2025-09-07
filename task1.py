import argparse
import shutil
from pathlib import Path


def parse_argv():
    parser = argparse.ArgumentParser(
        description="Copy all the files in from source directory to output directory soring by extension.")
    parser.add_argument("-s", "--source", type=Path, required=True, help="Source directory")
    parser.add_argument("-d", "--destination", type=Path, default="dist", help="Destination directory")
    return parser.parse_args()


def copy_file(destination, element):
    try:
        file_extension = element.suffix[1:] if element.suffix else 'no_extension'
        output_directory = destination / file_extension
        output_directory.mkdir(exist_ok=True, parents=True)

        destination_path = output_directory / element.name

        if not destination_path.exists():
            shutil.copy(element, output_directory)
        else:
            print(f"WARNING: File already exists, skipping: {destination_path}")
    except PermissionError:
        print(f"ERROR: Permission denied for {element}. Skipping.")
    except FileNotFoundError:
        print(f"ERROR: File or directory not found: {element}. It may have been deleted.")
    except shutil.SameFileError:
        print(f"ERROR: Source and destination paths are the same file: {element}. Skipping.")
    except Exception as e:
        print(f"ERROR: An unknown error occurred while processing {element}: {e}")


def sort_and_copy(source, destination):
    destination.mkdir(exist_ok=True, parents=True)

    for element in source.iterdir():
        if element.is_dir():
            sort_and_copy(element, destination)
        else:
            copy_file(destination, element)


def main():
    args = parse_argv()
    source: Path = args.source
    destination = args.destination

    if source.exists() and source.is_dir():
        sort_and_copy(source, destination)


if __name__ == "__main__":
    main()
