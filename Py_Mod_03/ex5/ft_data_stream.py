from typing import Generator, TypeAlias
import random

Genex5: TypeAlias = Generator[tuple[str, str], None, None]


def gen_event() -> Genex5:
    players = ["bob", "alice", "dylan", "charlie"]
    actions = ["run", "eat", "sleep", "grab", "move",
               "climb", "use", "release"]
    while True:
        event = (random.choice(players), random.choice(actions))
        yield (event)


def consume_event(lst_event: list[tuple[str, str]]) -> Genex5:
    while True:
        index = random.randrange(len(lst_event))
        event = lst_event[index]
        del (lst_event[index])
        yield (event)


def main() -> None:
    print("=== Game Data Stream Processor ===")
    gen = gen_event()
    for i in range(0, 1000):
        event = next(gen)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")

    lst_event = []
    for i in range(0, 10):
        lst = [next(gen)]
        lst_event += lst
    print(f"Built list of 10 events: {lst_event}")
    consume = consume_event(lst_event)
    for i in range(0, 10):
        event = next(consume)
        print(f"Got event from list: {event}")
        print(f"Remains in list: {lst_event}")


if __name__ == "__main__":
    main()
