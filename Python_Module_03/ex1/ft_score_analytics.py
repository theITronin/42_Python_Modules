import sys


def process_lst(args_len: int) -> list[int]:
    my_lst: list[int] = []
    if (args_len == 1):
        return (my_lst)
    for args in sys.argv[1:]:
        try:
            my_lst += [int(args)]
        except ValueError:
            print(f"Invalid parameter: '{args}'")
            continue
    return (my_lst)


def main() -> None:
    print("=== Player Score Analytcs ===")
    my_lst = process_lst(len(sys.argv))
    if not my_lst:
        print(
                "No scores provided. "
                "Usage: python3 ft_score_analytics.py <score1> <score2> ..."
            )
        return
    print(f"Scores processed: {my_lst}")
    print(f"Total players: {len(my_lst)}")
    print(f"Total score: {sum(my_lst)}")
    print(f"Average score: {sum(my_lst) / len(my_lst)}")
    print(f"High score: {max(my_lst)}")
    print(f"Low score: {min(my_lst)}")
    print(f"Score range: {max(my_lst) - min(my_lst)}")


if __name__ == "__main__":
    main()
