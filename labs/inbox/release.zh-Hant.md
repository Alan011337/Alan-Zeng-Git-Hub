[English](release.md) · [信箱實驗](README.zh-Hant.md)

# 兩個模型的準確率都超過 98%，你會讓哪個上線？

週五下午，申請即將截止。團隊今天只來得及看完 100 則提醒。同事帶來一個好消息：「新版能多找到六封面試邀請。」

你會想追問一句。**為了多找到這六封，我們得多開幾封信？**

兩個版本都讀過同一批 1,000 封虛構郵件，其中有 100 封面試邀請。每則提醒都得有人看過。測試前，團隊就約好兩個條件。**最多看 100 則提醒，最多漏掉五封邀請。**

| 點選版本實測 | 找到的邀請 | 誤報 | 準確率 |
| --- | ---: | ---: | ---: |
| [A 版](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/inbox/?actual=100&tp=90&fp=4#try) | 90 | 4 | 98.6% |
| [B 版](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/inbox/?actual=100&tp=96&fp=8#try) | 96 | 8 | 98.8% |

選 A、選 B，還是兩個都先等等？試著用一句話把決定寫給同事。

<details>
<summary>看決策理由</summary>

**兩版都暫緩。** A 版要看 94 封，來得及，卻漏掉十封邀請。B 版只漏四封，卻得看 104 封。為了多找到六封邀請，得多看十封信。

同事說：「那只顯示前 100 則就好啦？」如果排在最後的四封全是誤報，仍然只漏四封。如果全是邀請，就會漏掉八封。光看總數，你不知道這四封排在哪裡。請同事拿出排序清單，對照正確答案，重算前 100 則裡有幾封邀請。

</details>

[把第 101 封信換成面試邀請](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/review/?tail=1000#cut)，再試著把第 102 封也換掉。模型的分數沒變，產品還符合條件嗎？也可以[看 30 秒短片](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/review/#film)。

## 動手改一次

打開 B 版，保留找到的 96 封邀請。把誤報調到剛好看得完。再少找到一封，誤報上限會怎麼變？

<details>
<summary>核對兩個臨界點</summary>

[找到 96 封、誤報四封](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/inbox/?actual=100&tp=96&fp=4#try)，剛好看完 100 則。[找到 95 封、誤報五封](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/inbox/?actual=100&tp=95&fp=5#try)，兩項條件都剛好達標。再少找到一封，即使需要看的信變少，也過不了關。

滑桿可以排出理想結果，實際模型未必做得到。選好判定門檻後，還要換一批有正確標記、沒用來調整門檻的信件再測。

</details>

在本目錄執行 `python3 release_check.py` 與 `python3 -m unittest`，也可以直接[閱讀判斷程式](release_check.py)。

*Insightful Reading · 虛構教學情境，AI 協作製作。*
