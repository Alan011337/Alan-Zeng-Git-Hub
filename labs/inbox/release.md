[繁體中文](release.zh-Hant.md) · [Inbox lab](README.md)

# Both models clear 98% accuracy. Would you ship either?

It’s Friday. Your team can review 100 alerts before the application window closes. A colleague offers a new model that catches six more interview invitations. You have one question for them. **How many more messages will we have to open?**

Both versions scored the same 1,000 fictional emails, including 100 invitations. The team set two limits before testing. Review at most **100 alerts** and miss at most **five invitations**. Every alert needs a human decision.

| Open the simulator | Invitations caught | False alerts | Accuracy |
| --- | ---: | ---: | ---: |
| [A](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/inbox/en/?actual=100&tp=90&fp=4#try) | 90 | 4 | 98.6% |
| [B](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/inbox/en/?actual=100&tp=96&fp=8#try) | 96 | 8 | 98.8% |

Choose A, B, or neither. Write a one-sentence release note before you look.

<details>
<summary>Open the decision</summary>

**Hold both.** A fits the queue with 94 alerts but misses ten invitations. B misses only four but creates 104 alerts. Six more catches cost ten more reviews.

What if you simply hide the last four alerts? If all four are false alarms, B still misses four invitations. If all four are genuine, it misses eight. The totals tell us nothing about their order. Ask for the ranked list and check the first 100 against the labels.

</details>

[Put a real invitation at rank 101](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/review/en/?tail=1000#cut), then switch the label at rank 102 as well. The model’s accuracy is unchanged. Does the product still pass? [Watch the 30-second film](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/review/en/#film).

## Can you get B through both checks?

Keep all 96 catches. Move the false-alert slider until the queue just fits. Then lower catches by one and find the new limit.

<details>
<summary>Check both boundaries</summary>

[96 catches and four false alerts](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/inbox/en/?actual=100&tp=96&fp=4#try) use all 100 slots. [95 and five](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/inbox/en/?actual=100&tp=95&fp=5#try) also fit, with zero margin on either limit. One more miss fails even if the queue gets shorter.

The sliders describe possible outcomes. A real model might never reach those combinations. Test the chosen threshold on fresh, labeled mail before drawing a deployment conclusion.

</details>

From this directory, run `python3 release_check.py` and `python3 -m unittest`. [Inspect the checks](release_check.py).

*Insightful Reading · Synthetic exercise created with AI assistance.*
