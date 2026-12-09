def input_temperrature(temp_str: str) -> int:
    temp_int = int(temp_str)
    return (temp_int)


def test_temperature(temp_str: str) -> None:
    try:
        print(f"Input data is '{temp_str}'")
        temp_int = input_temperrature(temp_str)
        print(f"Temperature is now {temp_int}°C\n")
    except Exception as e:
        print(f"Caught input_temperature error: {e}\n")


if __name__ == "__main__":
    print("=== Garden Temperature ===\n")
    test_temperature("25")
    test_temperature("abc")
    print("All test completed - program didn't crash!")
