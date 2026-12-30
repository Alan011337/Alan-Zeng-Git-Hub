# How far did the paper crane get?

[繁體中文](README.zh-Hant.md) · [Try the interactive exercise](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/replies/en/)

Two posts teach the same paper crane. Post A has eight replies. Post B has three. If you want to hear from readers who tried a fold and can tell you how it went, which thread would you open first?

This is a fictional exercise. All names and labels are built into the script. It runs offline using only the Python standard library.

## Run the example

From this directory, run the first command to print the counts and the second to check the tests.

```sh
python3 replies.py
python3 -m unittest -v test_replies
```

| Post | All replies | Author replies | Reader replies | Distinct readers | Distinct readers reporting a result or difficulty |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 8 | 3 | 5 | 3 | 1 |
| B | 3 | 0 | 3 | 3 | 2 |

Each row pairs a speaker with a label assigned by hand. The author’s responses carry the label `reply`. A reader might ask about a missing diagram (`missing`), say thanks (`thanks`) or save the post (`saved`). We use `tried` only when someone describes a specific outcome or difficulty after attempting a fold. The script makes no guesses about what readers did.

Yu reports back twice on A. Each message adds one to the reader reply count. Add the same name twice to a Python `set`, though, and it still holds just one Yu. That leaves one reader reporting back on A and two on B. The table can’t tell us how many people quietly finished a crane.

## Add one reply

Try adding `("Yu", "tried")` to the end of `POST_A`. Then replace that extra entry with `("An", "tried")`. Both versions have nine replies. Which version changes the last column? To keep the sample unchanged, see `test_one_new_message_two_possible_outcomes` in the tests.

Created with AI assistance. No real social media data was collected.
