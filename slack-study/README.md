# slack-study

Webhook で送れるようになった後の続きとして、Slack の Web API を Python から使う練習です。1 → 4 の順に進めます。
これまでの経過は [学習記録.md](学習記録.md) にあります。

| ファイル | 内容 | 使う API |
|---|---|---|
| slack_lesson1.py | トークンの確認 | auth.test |
| slack_lesson2.py | メッセージを1件送る | chat.postMessage |
| slack_lesson3.py | for ループで続けて送る | chat.postMessage |
| slack_lesson4.py | 読み取り → 絞り込み → 並べ替え → 返信 | conversations.history |

## Webhook の練習との違い
Webhook は「送る」だけ。ここで使うボットトークンなら「読む」「返信する」もできます。

## 準備（最初の1回だけ）
毎朝の日報に影響しないよう、日報用とは別のアプリと別のチャンネルを使ってください。環境変数 `SLACK_WEBHOOK_URL` は日報が使っているので、変更しないでください。

1. https://api.slack.com/apps で「Create New App」→「From scratch」を選び、練習用のアプリを作る（例：Study Bot）。
2. 「OAuth & Permissions」→「Bot Token Scopes」に `chat:write` と `channels:history` を追加する。
3. 同じページでワークスペースにインストールし、`xoxb-` で始まるトークンをコピーする。
4. 練習用の公開チャンネルを新しく作り、そこで `/invite @アプリ名` を実行し、ボットを入れる。
5. チャンネル名をクリックし、詳細画面の下にあるチャンネル ID（`C` で始まる）をコピーする。
6. PowerShell で次を実行し、VS Code を完全に閉じて開き直す。

```powershell
setx SLACK_BOT_TOKEN "xoxb-..."
setx SLACK_CHANNEL_ID "C..."
```

トークンはパスワードと同じです。コードに書いたり、GitHub に上げたりしないでください。

## よくあるエラー
- `KeyError: 'SLACK_BOT_TOKEN'`：環境変数が未設定、または VS Code を開き直していない
- `invalid_auth`：トークンが違う
- `not_in_channel`：ボットをチャンネルに招待していない
- `channel_not_found`：チャンネル ID が違う
- `missing_scope`：権限が足りない。追加後にアプリの再インストールが必要
