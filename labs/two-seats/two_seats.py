"""A small, sequential example of a waitlist with two seats. No external I/O."""


def replay(events, *, count_every_tap=False):
    """Yield (seated, waiting) after each (event_id, action) pair.

    Run one ordered log from the beginning. Each new intent gets a new ID.
    count_every_tap allows both repeated taps and repeated deliveries.
    A reused ID with a different action remains invalid in both modes.
    """
    queue = []
    seen = {}
    for event_id, action in events:
        if not isinstance(event_id, str) or not event_id.strip():
            raise ValueError("Expected a nonempty event ID")
        if action not in ("+A", "+B", "+C", "-A", "-B", "-C"):
            raise ValueError("Expected +A, +B, +C, -A, -B or -C")
        if event_id in seen and seen[event_id] != action:
            raise ValueError("Event ID reused with a different action")
        if count_every_tap or event_id not in seen:
            seen[event_id] = action
            sign, person = action
            if sign == "+" and (count_every_tap or person not in queue):
                queue.append(person)
            elif sign == "-" and person in queue:
                queue.remove(person)
        yield tuple(queue[:2]), tuple(queue[2:])


EXAMPLE = (
    ("e1", "+A"), ("e2", "+B"), ("e3", "+A"),
    ("e4", "+C"), ("e5", "-A"), ("e6", "+A"),
)


def display(state):
    seated, waiting = state
    return f"{''.join(seated) or '-':>2} / {''.join(waiting) or '-':<3}"


if __name__ == "__main__":
    print("Each column shows seated / waiting. A dash means empty.")
    print("step  tap     one per person    every tap")
    correct = replay(EXAMPLE)
    broken = replay(EXAMPLE, count_every_tap=True)
    for step, ((_, tap), good, bad) in enumerate(zip(EXAMPLE, correct, broken), 1):
        print(f"{step:>4}  {tap:>3}     {display(good)}        {display(bad)}".rstrip())
