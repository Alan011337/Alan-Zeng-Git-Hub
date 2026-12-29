# Eleven alerts. One invitation.

[繁體中文](README.zh-Hant.md) · [Try the interactive inbox](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/inbox/en/)

An AI assistant flags 11 emails as partnership invitations. You open them. Ten are false alarms. How can the assistant be right 99% of the time?

In this fictional inbox, only one of 1,000 messages is an invitation. The assistant finds it and correctly leaves 989 other messages alone. That's 990 correct decisions. Your review queue, though, contains just 11 messages.

## Count what the reader sees

| Out of 1,000 messages | Flagged | Left alone |
| --- | ---: | ---: |
| Invitation | 1 caught (TP) | 0 missed (FN) |
| Other email | 10 false alerts (FP) | 989 correctly ignored (TN) |

- **Accuracy** asks how often the decision was correct. (TP + TN) / 1,000 = 99%.
- **Precision** asks how many alerts were genuine. TP / (TP + FP) = 1/11 ≈ 9.1%.
- **Recall** asks how many invitations were caught. TP / (TP + FN) = 1/1 = 100%.

## Try three inboxes

Run these commands in this folder with Python 3. Only the standard library is used.

```sh
python3 inbox.py
python3 inbox.py --actual 1 --tp 0 --fp 0
python3 inbox.py --actual 100 --tp 90 --fp 10
python3 -m unittest -v
```

The second command silences every alert. Accuracy rises to 99.9% and the only invitation is lost. Recall is zero. Precision is undefined because there are no alerts to inspect.

The third changes the mix of mail and the number caught. Of 100 invitations, 90 are caught and 10 missed. Another 10 messages trigger false alerts, leaving 890 correctly ignored. Accuracy is 98%, precision and recall are both 90%. These examples illustrate the arithmetic. To compare two assistants, test them on the same labeled messages.

**Your turn.** Keep all 90 catches in the third inbox. How many false alerts can you allow if you want at least 95% precision? Try changing `--fp` before opening the answer.

<details>
<summary>Check the limit</summary>

Four. At four false alerts, 90/94 ≈ 95.7%. At five, 90/95 ≈ 94.7%. Now decide whether you can afford to miss ten invitations.

</details>

The script accepts 1–100 invitations, 0–actual catches, and 0–100 false alerts. It uses exact fractions and rounds only for display. All counts are invented. No model runs or mailbox access are required.

**Next exercise** · [Both models clear 98%. Would you ship either?](release.md)

*Insightful Reading · Created with AI assistance.*
