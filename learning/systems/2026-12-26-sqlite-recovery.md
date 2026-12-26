# Systems｜更新競合・障害回復・操作IDの永続化（2026-12-26）

[前回の読み取り](2026-12-26-sqlite-read-consistency.md) · [更新競合](../../notebooks/sqlite-write-conflict.ipynb) · [障害回復](../../notebooks/sqlite-transaction-recovery.ipynb)

2冊はMacのJupyter表示から復元した実習版。元ファイルの完全複製ではない。整形・コメント・メタデータを整理し、個人用の追加セルと操作IDは除外。各冊を別カーネルで上から実行。表示出力はMac、別環境の再検証はSQLite 3.55.0で結果を照合した。

## 最後の1個

2接続が各々1を読んでから順に書く。Falseでは両方が0を代入して2件成立、Trueでは条件付き減算の更新行数で判断し1件成立。どちらも残数0。非負制約だけでは過剰受注を検出できない。残数＋成立数＝1も検査する。

## 子プロセス停止後の再接続

MacはSQLite 3.46.1、journal_mode=DELETE。前回のWAL実験と区別。各回、独立した一時DB。初期在庫1。出荷待ちは同一DB内。設定セルのtransactionとstop_afterを変え観察セルを再実行する。

| 一括確定 | 停止直前 | 在庫・注文・出荷待ち | 根拠 |
|---|---|---|---|
| False | 2 注文登録 | 0・1・0 | Macで条件違反を確認、別環境でも再現 |
| True | 2 注文登録 | 1・0・0 | Mac画面 |
| True | 3 出荷待ち登録 | 1・0・0 | 別環境で確認。Macの旧出力は未回収 |
| True | 4 COMMIT | 0・1・1 | Mac画面 |

3と4の差はCOMMIT。処理中の強制終了を対象とし、電源断や外部サービスへの配送は対象外。

## 再送と永続化

Macでuuid.uuid4()を一度だけ呼び、同じIDを3回表示。requests(request_id TEXT PRIMARY KEY, food TEXT, quantity INTEGER)へ保存・commitし、カーネルだけを再起動。変数参照はNameError、SQLiteのSELECTでは同じIDとにんじん1個を復元。

別環境の模擬再送では初期在庫2。操作IDを一意に登録できた時だけ同一トランザクションで減算。初回、同じID、新IDの順に残数1、1、0。実通信・アプリ本番は対象外。次はキューからの再配信と処理済み記録を扱う。
