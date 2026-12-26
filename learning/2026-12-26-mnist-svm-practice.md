# MNISTの横位置とSVMの正解率（2026-12-26）

[Apple Silicon MacのDocker・Jupyter手順と稼働確認](../docs/docker-setup-mac.md#稼働確認記録2026-12-26-jst) · [出力付き実習Notebook](../notebooks/mnist-svm-comparison-practice.ipynb) · [比較教材](../notebooks/mnist-svm-comparison.ipynb)

同じ画像を使い、横位置をそろえた後に線形SVMとRBFカーネルSVMの正解率を比べた。学習にはMNISTの学習分割の先頭6,000枚、採点には公式テスト分割の全10,000枚を使用。テスト画像は元、右3画素、左3画素の3条件とし、それぞれ筆跡の左右端の中点を列13に寄せ、784個の画素値を0〜1に正規化した。

## 保存出力で確認したこと

実習Notebookにはscikit-learn 1.9.1、NumPy 2.5.4での実行番号・出力を保存。手書き数字0〜9を各1枚表示し、「7」の例（テスト分割の番号0）では、元画像の筆跡が6〜21列、右移動後は9〜24列、左移動後は3〜18列だった。中央寄せ後は3条件とも6〜21列にそろった。保存出力の正解数は次の通り。

| モデル | 元の画像 | 右へ3画素 | 左へ3画素 |
| --- | ---: | ---: | ---: |
| 線形SVM | 8,666/10,000（86.66%） | 8,652/10,000（86.52%） | 8,669/10,000（86.69%） |
| RBFカーネルSVM | 9,466/10,000（94.66%） | 9,476/10,000（94.76%） | 9,469/10,000（94.69%） |

この学習枚数・前処理・モデル設定では、RBFの正解率が3条件とも約8ポイント高かった。位置ごとの差が小さいのは中央寄せ後の比較で、中央寄せを外した場合の精度は未計測。移動で画像の外に出た画素は中央寄せで復元できない。今回の引き継ぎでは保存済み出力を読み戻し、再学習と本人による説明・応用の確認は行っていない。

## 追試：評価画像の中央寄せあり・なし

[中央寄せ比較Notebook](../notebooks/mnist-svm-centering-practice.ipynb)では、前回と同じ設定で学習した線形SVMとRBF SVMを固定する。正解ラベルと評価元の1万枚も固定し、元画像・右3画素・左3画素の各条件で、評価時の横方向の中央寄せだけを変える。両条件とも784次元に展開し、画素値を0〜1に正規化する。

再開時は実行前の予想を記録し、まず「7」の筆跡の範囲と入力画像を左右の移動前後で確認する。採点セルの `evaluation_modes = (True,)` に `False` を加えると、正解数・正解率・両条件の差（pp）を表示し、次のセルでグラフを描く。新規カーネルでは冒頭から実行し、入力ファイルのSHA-256とライブラリ版も出力に残す。2026-12-26の保存時点で追試Notebookに実行出力はなく、中央寄せなしの正解率と条件間の差は未確認。

## データと出典

Yann LeCun、Corinna Cortes、C. J. C. BurgesのMNIST handwritten digit database。取得元はTensorFlow/Kerasの [`mnist.npz`](https://storage.googleapis.com/tensorflow/tf-keras-datasets/mnist.npz)。検収時のコンテナキャッシュのSHA-256は `731c5ac602752760c8e48fbffcf8c3b850d9dc2a2aedcf2cc48468fc17b673d1`。原データのファイルはコミットせず、Notebookに抜粋・移動・中央寄せした画像の図を保存した。図中のMNIST画像とその加工は [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) に従う。[データセットの出典と利用条件](https://www.tensorflow.org/api_docs/python/tf/keras/datasets/mnist/load_data)

## 同期時の照合

同期前にローカルのNotebook 4件を出力込みで退避し、チェックポイント4件も別途コピーした。公開教材と照合した結果は次の通り。

| ローカルの成果 | GitHubの同期元との差分 | 保存先 |
| --- | --- | --- |
| MNIST比較教材 | 全7セルの本文・出力は同一。違いはカーネル等のNotebookメタデータ | [GitHub教材](../notebooks/mnist-svm-comparison.ipynb)を使用。ローカル原本は退避済み |
| MNIST実習 | GitHubに同名ファイルなし。画像の3図と採点の出力を含む | [出力付き実習Notebook](../notebooks/mnist-svm-comparison-practice.ipynb) |
| 在庫分析 | GitHub側のNotebookはローカルの基点と同一。ローカル側に卸在庫の図、消費減少シナリオ、出力あり | [在庫分析Notebook](../notebooks/inventory_analysis.ipynb) |
| XGBoost | GitHub教材は深さ3。ローカル版は深さ1でMAE 8.80と散布図を保存 | [深さ3の教材](../notebooks/xgboost_first_run.ipynb) · [深さ1の実行版](../notebooks/xgboost-depth-1-executed.ipynb) |
