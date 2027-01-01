# Human Capability

自分で問いを立て、手法を選び、結果を解釈・変更・検証できる力を育てる。技術選択と実践、統計・MLからDL・Physical AIへの長期の道筋は[ロードマップ](ROADMAP.md)に置く。

- 実習では[学習契約](LEARNING_CONTRACT.md)と指定された[単元](learning/README.md)または[Notebook](notebooks)を使う。
- 手書き数字の追試は[Apple Silicon MacのDocker手順](docs/docker-setup-mac.md)と[MNISTの比較Notebook](notebooks/mnist-svm-comparison.ipynb)。ソース・結果・検証環境はその題材で照合する。
- 再現性の確認は[再実行手順](docs/reproduce.md)と該当テストを参照する。新規学習の入口から過去の試行一覧を読み直す必要はない。

過去の実行証拠・公開条件・資料リンクは[整理前のREADME](https://github.com/rolo9/capability-lab/blob/139f1029b18bfe521874f88f9c808cee6311022f/README.md)に保持する。公開可能な教材と検証のみをこのリポジトリに置く。

**通常の開始・再開**　ML・DL、Systemsともに[身近な疑問から始める](learning/human-capability-2-proposal.md#身近な疑問から始める2027-01-01)を優先する。下記の例は参考教材。

## 実践から基礎を見つける

[Human Capability 2.0 試行方針](learning/human-capability-2-proposal.md)（2026-12-12 試行採用）に、動画や開発から基礎を見つける進め方、スマホとMacの使い分け、下の再送例の追試をまとめた。

動画や質問がない再開時も、HCが実案件、Horizonの技術変化、既存実習、長期ロードマップから基礎の一題を選んで提示する。実践と体系学習を並行し、開発の話題が続いた次の学習機会は統計・ML・DL・Physical AIから選ぶ。原理を初めて学ぶ人にも読める短い例、条件を一つ変えた比較、次の設計やテストで使える問いを添える。関連する既存単元や一次教材を直接示す。すでに扱った題材は新しい判断が生じたときに再訪し、本人の理解は説明や応用の実例から確かめる。

### 最初の例　応答が消えたときに再試行できるか

合成在庫5個。使用操作Aは保存済みだが返信だけ届かず、Aを再送してから別の使用操作Bを送る。Pythonとメモリ内SQLiteで確認した残数は次の通り。

|処理|A|Aの再送|B|
|---|---:|---:|---:|
|受信ごとに1個引く|4|3|2|
|操作IDを一意に記録し、初回だけ同じトランザクションで1個引く|4|4|3|

同じ操作を繰り返しても効果が重複しない性質を冪等性という。再送では同じIDを使い、別の使用には別IDを発行する。IDの記録だけが先に確定すると、途中停止後の再送で本来の減算まで飛ばすため、両方を一緒に確定する。次の問いは「保存直前の中断と保存直後の応答消失のどちらでも、再送後の残数は4になるか」。上の比較で実行したのは重複入力の部分。参考 [SQLite Transactions](https://sqlite.org/lang_transaction.html)。
