import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    args_len = len(sys.argv)
    if (args_len == 1):
        print("No arguments provided!")
    else:
        print(f"Arguments received: {args_len - 1}")
        counter = 1
        for args in sys.argv[1:]:
            print(f"Argument {counter}: {args}")
            counter += 1
    print(f"Total arguments: {args_len}")
