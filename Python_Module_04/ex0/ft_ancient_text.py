import sys
from typing import IO


def main() -> None:
    if (len(sys.argv) != 2):
        print("Usage: ft_ancient_text.py <file>")
        return None
    print("=== Cyber Archives Recovery ===")
    print(f"Accesing file '{sys.argv[1]}'")
    try:
        file: IO[str] = open(sys.argv[1], "r")
    except OSError as e:
        print(f"Error opening file '{sys.argv[1]}': {e}\n")
        return None
    print("---\n")
    file_content = file.read()
    print(file_content)
    print("---")
    file.close()
    print(f"File '{sys.argv[1]}' closed.")


if __name__ == "__main__":
    main()
