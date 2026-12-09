def ft_aux_recursive(days: int) -> None:
    if (days > 0):
        ft_aux_recursive(days - 1)
    print(f"Day {days}")


def ft_count_harvest_recursive() -> None:
    days: int = int(input("Days until harvest: "))
    ft_aux_recursive(days)
    print("Harvest time!")
