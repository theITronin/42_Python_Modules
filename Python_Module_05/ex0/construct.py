import sys
import os
import site


def check_venv() -> bool:
    return (sys.prefix != sys.base_prefix)


def print_is_venv() -> None:
    print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
    print(f"Environment Path: {sys.prefix}")
    print("\nSUCCESS: You are working in an isolated enviroment!")
    print("Safe to install reagents without affecting\nthe global system.")
    packages = site.getsitepackages()
    print(f"\nReagent installation path:\n{packages[0]}")


def print_is_not_venv() -> None:
    print("Virtual Environment: None Detected")
    print("\nWARNING: You are in the global environnment!")
    print("Every reagent you innstall here leaks into the whoe system")
    print("\nTo seal the laboratory, run:\npython3 -m venv lab_env")
    print("source lab_env/bin/activate # On Unix")
    print("lab_env/bin/activate # On Windows")
    print("\nThen run this program again.")


def main() -> None:
    venv = check_venv()
    if venv:
        print("\nLABORATORY STATUS: The laboratory is sealed")
    else:
        print("\nLABORATORY STATUS: You are working in the open")
    print(f"\nCurrent Python: {sys.executable}")
    if venv:
        print_is_venv()
    else:
        print_is_not_venv()


if __name__ == "__main__":
    main()
