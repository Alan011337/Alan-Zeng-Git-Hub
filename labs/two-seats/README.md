# The headcount was right. The invitation went to the wrong person.

[繁體中文](./README.zh-Hant.md) · [Code](./two_seats.py) · [Tests](./test_two_seats.py)

You ask an AI assistant to build a sign-up form for a reading group. There are two chairs. You write one acceptance test.

> Never confirm more than two people.

The test passes. On the morning of the meeting, someone who canceled gets a reminder. The first reader on the waitlist is still waiting.

This is a fictional exercise. At what point could you have caught the mistake?

## Six moves on paper

One place per reader, including the waitlist. Keep people in arrival order. A second tap preserves your place. A cancellation promotes the next person in line. Canceling when absent does nothing. If you change your mind and sign up again, you join the back.

1. A signs up.
2. B signs up.
3. The screen hasn't refreshed. A taps again.
4. C signs up.
5. A cancels.
6. A changes their mind and signs up again.

Write both lists after each move. Guess when the first difference appears.

<details>
<summary>Check your answer · seated / waiting</summary>

| Move | One place per reader | Count every tap |
|---|---|---|
| 1　+A | A / — | A / — |
| 2　+B | AB / — | AB / — |
| 3　+A | AB / — | AB / A |
| 4　+C | AB / C | AB / AC |
| 5　−A | BC / — | BA / C |
| 6　+A | BC / A | BA / CA |

At step three, A is waiting for their own seat. At step five, deleting the first A promotes the second A. C stays outside. Both rooms have two people. The headcount test passes all six steps.

</details>

## Write a test that can fail

Try this prompt. Keep the table to yourself as an answer key.

> Simulate a two-seat reading group. A person can appear only once across both lists. Repeated taps preserve order. Cancellations promote the next reader in line. Returning readers join the back. Process +A, +B, +A, +C, −A, +A. List the confirmed and waiting readers after each step. Write a test that catches an error a capacity check would miss.

Look closely at step five.

```python
from two_seats import EXAMPLE, replay

seated, waiting = list(replay(EXAMPLE))[4]
assert (seated, waiting) == (("B", "C"), ())
```

Change the call to `replay(EXAMPLE, count_every_tap=True)`. Watch the assertion fail. Now you know the test can catch this particular mistake.

## Did A mean to come back?

Another `+A` arrives after step five. It could be a delayed copy of step one. It could also be a new decision. The name and the action look identical.

Give each decision an event ID. Reuse that ID on retries. If the old `e1` arrives again, the waitlist stays empty. If the new `e6` arrives, A joins the waitlist. Two distinct taps can still belong to the same person, so we also check whether that reader is already in line.

Next time you delegate a feature, ask which two outcomes would give you the same number but treat someone differently. That's a test worth keeping.

## Reproduce it

Download both Python files into one directory and run these commands there. The example uses only the Python 3 standard library and was tested with Python 3.12.

```sh
python3 two_seats.py
python3 -m unittest -v
```

A second model records the arrival time of each active reader and sorts by time. With three readers who can each join or cancel, there are 6⁶ = 46,656 six-action traces. The test assigns fresh IDs and compares both lists after every move. Separate examples cover old retries and conflicting IDs.

This in-memory model processes one ordered log. It sends no invitations and makes no promises about simultaneous requests, persistence or out-of-order delivery. The tests evaluate the sample code. They give no performance score for an AI model.

*Insightful Reading · An AI-assisted teaching example · [More exercises in English](https://tzuyangtseng.vercel.app/reading/en/)*
