
def secure_archive(file_name: str, o_mode: str,
                   w_str: str = "") -> tuple[bool, str]:
    try:
        with open(file_name, o_mode) as file:
            if o_mode == "r":
                str_content = file.read()
                content = True, str_content
            elif o_mode == "w":
                file.write(w_str)
                str_content = "Content successfully written to file"
                content = True, str_content
            else:
                content = False, "Invalid option"
            return (content)
    except OSError as e:
        content = False, f"{e}"
        return content


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' "
          "to read from a nonexistent file:")
    content = secure_archive("NONEXISTENT", "r")
    print(content)

    print("\nUsing 'secure_archive' "
          "to read from an inaccesible file:")
    content = secure_archive("INACCESIBLE", "r")
    print(content)

    print("\nUsing 'secure_archive' "
          "to read from a regular file:")
    content = secure_archive("test.txt", "r")
    print(content)

    print("\nUsing 'secure_archive' "
          "to write previous content to new file:")
    content = secure_archive("test.txt", "w", "Lets goooo")
    print(content)


if __name__ == "__main__":
    main()
