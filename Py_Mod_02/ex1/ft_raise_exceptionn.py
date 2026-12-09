def input_temperrature(temp_str: str) -> int:
    temp_int = int(temp_str)
    if (temp_int > 40):
        raise ValueError(
            f"{temp_int}°C is too hot for plants (max 40°C)\n"
        )
    if (temp_int < 0):
        raise ValueError(
            f"{temp_int}°C is too cold for plants (min 0°C)\n"
        )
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
    test_temperature("100")
    test_temperature("-50")
    print("All test completed - program didn't crash!")
