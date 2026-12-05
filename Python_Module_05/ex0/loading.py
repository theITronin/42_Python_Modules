from importlib import util, import_module

def check_package(pkg_name, description) -> bool:
    if util.find_spec(pkg_name):
        package = import_module(pkg_name)
        version = getattr(package, "__version__", "Unknown")
        print(f"[OK] {pkg_name} ({version}) - {description} ready")
        return True
    else:
        print(f"[MISSING] {pkg_name} - Not Installed")
        print("Installation guide:")
        print(f"[pip] pip install {pkg_name}")
        print(f"[poetry] poetry add {pkg_name}")
        return False
        
        
def main() -> None:
    print("\nREAGENT STATUS: Loading reagents...")
    print("\nChecking dependencies:")
    pandas = check_package("pandas", "Data manipulation")
    numpy = check_package("numpy", "Numerical computation")
    print(f"""\npip vs Poetry:
    requirements.txt declares what to install; pip resolves it at install time.
    pyproject.toml declares the same constraints, and Poetry pins the resolved
    versions in poetry.lock so every install is identical.
    """)
    
    if pandas and numpy:
        print("All reagents present and accounted for.")

if __name__ == "__main__":
    main()