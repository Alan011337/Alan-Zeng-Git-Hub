# You asked for one book. Why did two arrive?

[繁體中文](README.zh-Hant.md) · [Try the story in English](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/parcels/en/) · [繁中互動版](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/parcels/)

You ask an AI assistant to buy one copy of *A Field Guide to Tides*. The assistant sends request `A17`. No confirmation arrives. Should it try again?

Before you run the example, predict how many orders the shop has already accepted. Can the assistant tell from the timeout alone?

## Run locally

From this directory, use Python 3.10 or later. The example uses the standard library, sends no network requests and makes no purchases.

```sh
python orders.py
python -m unittest -v
```

## What the shop sees

Each cell starts with a fresh shop. Each order contains one book. Looking up an order stops the example at that point.

| What happened to the first attempt? | Look up A17 | Retry with A17 | Retry with A18 |
|---|---|---|---|
| Shop accepted A17, reply got lost | #401 | #401 | #401 and #402 |
| Request never reached the shop | No order | #401 | #401 |

In the first row, the shop already has a receipt for `A17`. It returns that receipt when the assistant repeats the same purchase with the same key. In the second row, the retry is the first request the shop ever sees. This is what idempotency buys us here. Either way, retrying with `A17` leaves one order.

Try using `A17` for a different title after the first purchase. The shop rejects the change and keeps the original order. Now imagine the reader says, “Please get another copy for my sister.” The assistant can use a fresh key, `A18`, for that new instruction. The same title can belong to two separate decisions.

## What the example leaves out

The shop serves one reader, processes requests one at a time and forgets everything when the program exits. The first request either arrived or vanished permanently. In a real system it could still be in flight when a lookup comes back empty. Check how the service handles concurrent requests, how long it keeps keys and whether it records the key and the purchase atomically. A key invented by the client only works if the shop honors it.

[Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) from the Amazon Builders’ Library explores these design choices.

This fictional teaching example, code and tests were developed with AI assistance.
