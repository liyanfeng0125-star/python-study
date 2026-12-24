# notion-study

Notion の API を Python から使う練習です。品質異常の記録を題材に、1 → 4 の順に進めます。

| ファイル | 内容 | 使う API |
|---|---|---|
| notion_lesson1.py | トークンの確認 | GET /v1/users/me |
| notion_lesson2.py | ページの中に表「品质异常记录（API）」を作る（1回だけ実行） | POST /v1/databases |
| notion_lesson3.py | for ループで3件書き込む | POST /v1/pages |
| notion_lesson4.py | 未解決で不良数3以上の記録を、多い順に表示する | POST /v1/data_sources/{ID}/query |

`notion_lesson2.py` は実行するたびに新しい表ができ、`notion_lesson3.py` は実行するたびに同じ3件が追加されます。

## 準備（最初の1回だけ）
会社の情報が入っていない、練習用のワークスペースとページを使ってください。

1. https://app.notion.com/developers/connections を開き、「New connection」を選ぶ（ワークスペースのオーナー権限が必要）。
2. 名前を付け、「Authentication method」で「API token」を選んで作成する。
3. 「Configuration」タブで「Read content」「Insert content」「Update content」を有効にし、API token をコピーする。
4. Notion で練習用のページを作り、右上の「•••」→「Connections」→「+ Add connection」で、作った接続を追加する。
5. ページの「Share」→「Copy link」でリンクをコピーする。URL の末尾にある32文字の英数字がページ ID（`?` より後ろは含めない）。
6. PowerShell で次を実行し、VS Code を完全に閉じて開き直す。

```powershell
setx NOTION_API_KEY "コピーしたトークン"
setx NOTION_PAGE_ID "32文字のページID"
```

7. `notion_lesson1.py`、`notion_lesson2.py` の順に実行する。2 で表示された ID を次のように設定し、もう一度 VS Code を開き直してから 3 と 4 に進む。

```powershell
setx NOTION_DATA_SOURCE_ID "表示されたID"
```

画面の言語や更新によって、ボタンの名前が少し違うことがあります。

トークンはパスワードと同じです。コードに書いたり、GitHub に上げたりしないでください。

## よくあるエラー
- `KeyError: 'NOTION_API_KEY'` など：環境変数が未設定、または VS Code を開き直していない
- `401`（unauthorized）：トークンが違う
- `403`（restricted_resource）：接続の権限が足りない。手順3を確認する
- `404`（object_not_found）：ID が違う、またはページに接続を追加していない。手順4を確認する
- `400`（validation_error）：送った内容の形が合っていない。表の列名を変えたときにも起きる
- `429`（rate_limited）：送る回数が多すぎる。少し待ってから実行する

## Slack の練習との違い
Notion は失敗すると `status_code` が 200 以外になります。Slack の Web API は失敗しても 200 のことが多く、JSON の `"ok"` を見ます。
