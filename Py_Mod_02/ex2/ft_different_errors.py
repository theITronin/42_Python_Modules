
def garden_operations(operation_number: int) -> int:
    if (operation_number == 0):
        int("abc")
    elif (operation_number == 1):
        operation_number/0
    elif (operation_number == 2):
        open("/non/existent/file")
    elif (operation_number == 3):
        "test" + 3
    return (operation_number)


def test_error_types(op_nbr: int) -> None:
    try:
        garden_operations(op_nbr)
        print("Operation completed successfully")
    except (ValueError, ZeroDivisionError, FileNotFoundError, TypeError) as e:
        print(f"Caught {e.__class__.__name__}: {e}")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    print("Testing operation 0...")
    test_error_types(0)
    print("Testing operation 1...")
    test_error_types(1)
    print("Testing operation 2...")
    test_error_types(2)
    print("Testing operation 3...")
    test_error_types(3)
    print("Testing operation 4...")
    test_error_types(4)
    print("\nAll error types tested successfully!")
