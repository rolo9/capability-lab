# 学習記録の索引

学ぶ順序は[現行ロードマップ](../ROADMAP.md)へ。この索引からは、概念と既存実習を振り返れる。

「k近傍法って何だっけ？」と思ったとき、手法の意味を思い出し、この取り組みで扱った事例やコードに戻るための入口。[学習ロードマップ](../ROADMAP.md)で、基礎からML、DL、Physical AIまでのつながりを確認できる。

## HC09の単元

- 共通の実行環境 — [Docker環境構築編（Apple Silicon Mac）](../docs/docker-setup-mac.md)

- 統計・AIの基礎 1 — [平均が0 gでも、測定のずれはある](statistics-ai/01-observations/README.md)
- 統計・AIの基礎 2 — [温度で予測を変えると、何がよくなるか](statistics-ai/02-reading-a-line/README.md)
- 統計・AIの基礎 3 — [前の9回で決めた予測は、次の測定でも使えるか](statistics-ai/03-holdout/README.md)

## まず概念を思い出す

| 思い出したいこと | 概念に戻る | 実習に戻る |
| --- | --- | --- |
| 最小二乗法・OLS・残差 | [何を最小にするか](2026-11-22-auto-ranking.md#最小二乗法) | [CSVから比較表まで](2026-11-22-auto-ranking.md#csvから比較表までをたどる) |
| 混同行列・TP・FP・FN・TN・再現率 | [4つのマスで何を数えるか](2026-11-23-digit-classification.md#分類の基礎--混同行列) | [手書き数字の評価結果](2026-11-23-digit-classification.md#実行で確認した事実) |
| 学習データ・検証データ・テストデータ・データ分割 | [3つの役割と分け方](2026-11-23-digit-classification.md#学習検証最終テストの分け方) | [画像の分割と比較](2026-11-23-digit-classification.md#実行で確認した事実) |
| 決定木・CART・ジニ不純度 | [どの境界で分けるか](2026-11-24-decision-tree-first-split.md#概念と計算) | [6件の計算・木の図・Python](2026-11-24-decision-tree-first-split.md#6件から分岐を作る) |
| 採用基準・最終テスト・ホールドアウト | [比較前に決めた設計](2026-11-24-classifier-acceptance.md#比較前に決めた設計) | [検証で選び、最終テストで判断](2026-11-24-classifier-acceptance.md#検証で選び最終テストで判断する) |
| 勾配ブースティング・残差・学習率 | [木を足して補正する意味](2026-11-24-gradient-boosting.md) | [4件の途中出力とPython](2026-11-24-gradient-boosting.md#pythonの入力と実行出力) |
| XGBoost・L2正則化・葉の重み | [補正値を抑える式](2026-11-24-xgboost-leaf-weights.md#1-式が意味すること) | [同じ4件でのPythonと出力](2026-11-24-xgboost-leaf-weights.md#3-pythonの入力と実行出力) |

iPhoneで思い出したいときは、まず概念のリンクを開く。式や表を読む前に一言で意味を思い出し、必要なら実習のリンクから具体例とコードをたどる。

## 実習から探す

| 調べたい言葉 | この取り組みで扱ったこと | 振り返る先 |
| --- | --- | --- |
| 移動平均・Rolling average | 出荷と消費の合成時系列で、何を平均するかによって指標の意味が変わることを確認 | [問いと考察](2026-10-30-time-series-and-reproducibility.md) · [Notebook](../notebooks/inventory_analysis.ipynb) |
| 可視化・Matplotlib | 図に使う列を消費から卸在庫に替えて再描画し、列と凡例がそれぞれ何を決めるかを確認 | [実際の図と再現手順](2026-11-19-hc08-visualization.md) · [Notebook](../notebooks/inventory_analysis.ipynb) |
| 決定木の深さ・XGBoost・勾配ブースティング | 合成スコアの予測で深さ1と3を実行し、同じ評価データの誤差を比較。旧実習の実行記録。現行の前提は[統計・AIの学習順](../ROADMAP.md#統計aiの基礎)を参照 | [実行結果、図、振り返り](2026-11-20-hc08-xgboost.md) · [Notebook](../notebooks/xgboost_first_run.ipynb) |
| 平均と線形回帰・単回帰・ベースライン | 傾きの有無をそろえた比較と、公開Autoの年式順検証 | [生成式・公開データ・実行結果](2026-11-21-mean-vs-linear.md) |
| 単回帰・線形回帰・最小二乗・ベースライン | 温度によるセンサーのずれを平均基準と比較する実習 | [復習の問いと実習](2026-11-21-sensor-temperature-regression.md) |
| 多項式回帰・2次回帰・非線形変換 | Autoで入力を固定し、直線と2次式を全体と馬力帯別で比較 | [学習記録](2026-11-21-linear-vs-quadratic.md) |
| モデル評価・MAE・上位10件・特徴量選択 | 2次回帰でMAEが下がっても、試験に回す10台は変わらなかった。見逃しから次に試す特徴量を決めた | [問い・結果・判断・再実行](2026-11-22-auto-ranking.md) |
| k近傍法・KNN・k-nearest neighbors | 入力が似ている過去の事例から予測する手法。この取り組みでの実習記録はこれから | [ロードマップ上の位置づけ](../ROADMAP.md#決定木の横にあるml手法) |
| 二値分類・再現率・誤検出率・混同行列 | 手書きの8を拾い、確認の負担と見逃しを計測 | [分類の設計・実行記録](2026-11-23-digit-classification.md) |

## 現行の決定を探す

2026-12-12　[動画相談の検索案](human-capability-2-proposal.md#macで確かめる一件と長期の積み上げ)から、候補の順位を決める前に、どの記録を回答の根拠にできるかを考えた。スマホでの比較実習。次の3件は同じ年、同じ議題を想定した架空の記録。

| ID | 日付 | 種別 | 状態 | 本文 |
|---|---|---|---|---|
| A | 12/1 | 決定 | 失効 | 毎日更新する |
| B | 12/8 | 決定 | 有効 | 毎日更新を停止する |
| C | 12/10 | 回顧 | 参考 | 毎日更新を振り返る |

Markdownの表でも人はBを選べる。下のSQLでは同じ情報を列に分け、選び方を繰り返し実行できる。一つの議題につき有効な決定は最大1件と仮定した。

```sql
CREATE TABLE docs(id TEXT PRIMARY KEY, day TEXT, topic TEXT, kind TEXT, state TEXT, body TEXT);
INSERT INTO docs VALUES
 ('A','12-01','Hub','決定','失効','毎日更新する'),
 ('B','12-08','Hub','決定','有効','毎日更新を停止する'),
 ('C','12-10','Hub','回顧','参考','毎日更新を振り返る');
SELECT id FROM docs WHERE topic='Hub' ORDER BY day DESC LIMIT 1;
SELECT id FROM docs WHERE topic='Hub' AND kind='決定' AND state='有効';
CREATE UNIQUE INDEX one_current ON docs(topic) WHERE kind='決定' AND state='有効';
UPDATE docs SET state='有効' WHERE id='A';
```

HCがメモリ内SQLite 3.53.1で実行。新しい順の先頭はC、有効な決定はB。最後の行は意図的な反例で、Aの再有効化は一意性違反となり、Bだけが有効のまま。制約は有効な行が0件になることや、内容の正しさまでは保証しない。議題を「日次更新」と「閲覧権限」に分けたい場合、何を1行にするかが次の問い。

本人は動画相談で検索の組み合わせを提案し、「すすめて」で再開。追加の資料提出・Mac操作なし。選択条件・制約はHCの実演で、本人による変更・検証、負担感、所要時間、実運用上の効果は未確認。実際のシステムへの採否は未決定。

## 実習の区切りで残すこと

- **入口**は手法名とよく使う別名。索引から事例へリンクする。
- **事例**には、何を知りたかったか、どんなデータで何を試したか、結果の図や数値、Notebookやコードへのリンクを残す。
- **振り返り**には、なぜその手法を選んだか、どんな条件で役立つか、学習者が言葉にした気づき、残った疑問を残す。実行結果と理解の記録は、それぞれ確認できた根拠を書く。

AIが実習の記録を整理して索引を更新する。実習を再開するときは、索引から以前の問いと結果を確認できる。
