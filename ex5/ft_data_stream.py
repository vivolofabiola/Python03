#!/usr/bin/env python3
import typing
import random

players = ["alice", "bob", "charlie", "dylan"]
actions = ["run", "eat", "sleep", "grab", "move",
           "climb", "swim", "use", "release"]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        player = random.choice(players)
        action = random.choice(actions)
        yield (player, action)


def consume_event(
        events: list[tuple[str, str]]
        ) -> typing.Generator[tuple[str, str], None, None]:
    while events:
        remove_event = random.choice(events)
        yield remove_event
        events.remove(remove_event)


def main() -> None:
    print("=== Game Data Stream Processor ===")
    event_generator = gen_event()
    list_events: list[tuple[str, str]] = []
    for i in range(1000):
        event = next(event_generator)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")
        if len(list_events) < 10:
            list_events.append(event)
    print(f"Built list of 10 events: {list_events}")
    for event in consume_event(list_events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {list_events}")


if __name__ == "__main__":
    main()
