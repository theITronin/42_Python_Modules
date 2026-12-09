import sys
from typing import IO


def open_file(file_name: str, o_mode: str) -> IO[str] | None:
    try:
        file: IO[str] = open(file_name, o_mode)
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{file_name}': {e}\n")
        return None
    return file


def dump_content(content: str) -> None:
    print("---\n")
    print(content)
    print("---")


def main() -> None:
    if (len(sys.argv) != 2):
        print("Usage: ft_ancient_text.py <file>")
        return None
    print("=== Cyber Archives Recovery ===")

    print(f"Accesing file '{sys.argv[1]}'")
    file = open_file(sys.argv[1], "r")
    if file is None:
        return None
    file_content = file.read()
    dump_content(file_content)
    file.close()

    print(f"File '{sys.argv[1]}' closed.\n")
    print("Transform data:")
    f_content = file_content.replace("\n", "#\n")

    dump_content(f_content)
    print("Enter new file name (or empty): ", end="")
    sys.stdout.flush()
    new_file_arg = sys.stdin.readline()
    new_file_arg = new_file_arg.strip("\n")
    if not new_file_arg:
        print("Not saving data.")
        return None
    print(f"Saving Data to '{new_file_arg}'")
    new_file = open_file(new_file_arg, "w")
    if new_file is None:
        print("Data not saved")
        return None
    new_file.write(f_content)
    print(f"Data saved in file '{new_file_arg}'.")
    new_file.close()


if __name__ == "__main__":
    main()
