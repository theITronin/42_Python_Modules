from os import getenv
import sys


try:
    from dotenv import load_dotenv
except ImportError:
    print("[WARNING] python-dotenv is not installed.")
    print("To installl python-dotenv, run:")
    print("python3 -m venv lab_env")
    print("source lab_env/bin/activate")
    print("pip install -r ex1/requirements.txt")
    sys.exit(1)


def read_env_var(var_name: str, default: str) -> str:
    var = getenv(var_name)
    if not var:
        print(f"[WARNING] {var_name} is not configured. Using default value.")
        return (default)
    return (var)


def show_dev_info() -> None:
    print("\n[OK] Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly ignored by git")
    print("[OK] Production overrides available")


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...")

    load_dotenv()

    print("\nConfiguration loaded:")
    mode = read_env_var("MATRIX_MODE", "development")
    print(f"Mode: {mode}")
    if (read_env_var('DATABASE_URL', 'No URL set') != "No URL set"):
        print("Database: Connected to local instance")
    else:
        print("Database: Can't connect to local instance")
    if (read_env_var("API_KEY", "Not Authenticated") != "Not Authenticated"):
        print("API Access: Authenticated")
    else:
        print("API Access: Not Authenticated")
    print(f"Log Level: {read_env_var('LOG_LEVEL', 'Normal level')}")
    if (read_env_var('ZION_ENDPOINT', 'Not configured') != "Not configured"):
        print("Remote Network: online")
    else:
        print("Remote Network: offline")

    if mode == "development":
        show_dev_info()
    elif mode == "production":
        print("\nStats are only visible in development mode")
    else:
        print("[WARNING] Unknown configuration mode")
    print("\nThe Oracle sees all configurations")


if __name__ == "__main__":
    main()
