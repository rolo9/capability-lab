# MacでPythonを動かすためのDocker環境構築

このページのゴールは、**手元に教材と実行環境を作り、最初のPythonプログラムがCSVを読めるところまで確認すること**です。Apple Silicon搭載のMacを例に進めます。環境の構築と動作確認にはCapability Labの公開教材を使います。別の教材から来た方も、手順4でPythonの動作を確認したあと、元の教材に戻って、その教材の実行手順に進めます。Appleメニューの「このMacについて」で「チップ」がApple Mシリーズか確認できます。別の環境を使う方は、末尾の[Mac以外で実行する場合](#mac以外で実行する場合)から始めてください。

## 1. GitHubで何を準備するか

やりたいことによって、準備が変わります。

| やりたいこと | 準備 |
| --- | --- |
| 教材を読む・ダウンロードして実行する | この教材は公開されています。GitHubアカウントやログインは不要です。MacにはGitを用意します。 |
| 手元でコードを変え、変更履歴を残す | Gitに自分の名前とメールアドレスを設定します。コミットは手元に残ります。 |
| 自分のGitHubでも学習記録を管理する | GitHubアカウントを作成し、ログインします。元のリポジトリに書き込む権限がなければ、ページ右上の **Fork** から自分のコピーを作ります。手元には自分のコピーをクローンし、GitHub CLIなどで書き込み用の認証を設定します。 |

GitHubでの保存まで行う場合は、[フォークの作り方](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo)と、[GitHub CLIのログイン手順](https://cli.github.com/manual/gh_auth_login)を使えます。GitHub CLIをインストールして `gh auth login` を実行し、GitHub.com、HTTPS、ブラウザでのログインを選び、Gitの認証を設定します。フォークを使う場合は、次の取得手順のURLを自分のフォークのURLに置き換えます。

## 2. Macで道具を準備する

MacのSpotlightで「ターミナル」を検索して開きます。次のコマンドを一行ずつ入力し、Enterを押します。

```sh
git --version
make --version
```

どちらもバージョンが表示されれば準備完了です。インストール画面が出たら、Appleのコマンドライン・デベロッパツールをインストールします。表示されずコマンドが見つからない場合は `xcode-select --install` を実行し、インストール後に上の2行をもう一度試します。

続いて、[Dockerの公式手順](https://docs.docker.com/desktop/setup/install/mac-install/)で自分のmacOSが対応していることを確認し、Apple Silicon版のDocker Desktopをインストールして起動します。ターミナルで次を実行します。

```sh
docker info --format '{{.ServerVersion}}'
```

Dockerのサーバーバージョンが表示されたら先に進めます。接続エラーが出たら、Docker Desktopが起動し終わるまで待ってから再実行します。初回は教材と依存パッケージの取得にネット接続を使います。Mac側にPythonを入れる必要はありません。

## 3. 教材を置き、実行環境を作る

**初めて作る場合のおすすめは `~/workspace/capability-lab` です。** `~` は自分のホームフォルダ、`workspace` は教材やコードをまとめて置くフォルダです。以下はこの配置で進める例です。別の場所に置きたい方は、最初の2行の `~/workspace` を選んだ場所にそろえて変更してください。すでに教材を取得している方は、今ある教材フォルダに移動し、下の `make up` から進めます。

```sh
mkdir -p ~/workspace
cd ~/workspace
git clone https://github.com/rolo9/capability-lab.git
cd capability-lab
pwd
```

`git clone` はGitHubの教材を手元にコピーします。`pwd` は、ターミナルが今いる場所を表示します。おすすめの配置なら、表示の末尾は `/workspace/capability-lab` になります。同じ名前のフォルダがあると表示されたら、その場所にはすでにファイルがあります。上書きせず、取得済みのリポジトリならそのフォルダに移動します。使う単元のファイルが手元にあることも確認します。

手元でコミットを作る方は、このフォルダで次のように設定できます。例の名前とメールアドレスは自分の値に置き換えます。公開する記録に個人メールを載せたくない場合は、[GitHubの設定で確認できる noreply アドレス](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address)を使えます。

```sh
git config user.name "Your Name"
git config user.email "YOUR_GITHUB_NOREPLY_ADDRESS"
```

同じフォルダで `make up` を実行します。

```sh
make up
```

[Makefile](../Makefile)が、[Dockerfile](../Dockerfile)の定義からPythonなどを含む**イメージ**を作り、そのイメージを使って `capability-lab-jupyter` という**コンテナ**を起動します。初回はダウンロードを伴うので、プロンプトが戻るまで待ちます。コンテナ名が既に使われているという表示が出た場合は、次の手順で、そのコンテナがどのフォルダを使っているか確認してください。

## 4. マウントとPythonを確かめる

**マウント**は、Macのフォルダをコンテナ内からも見えるようにする仕組みです。現在の `make up` は、起動した場所の教材フォルダ全体をコンテナ内の `/app` に接続します。教材の置き場所を変えたときも、そのフォルダから起動すれば、教材内のコマンドに出てくる `/app` はそのまま使えます。次のコマンドで、実際に起動しているコンテナの接続先を確認できます。

```sh
pwd
docker inspect --format '{{range .Mounts}}{{.Type}} {{.Source}} -> {{.Destination}}{{println}}{{end}}' capability-lab-jupyter
```

2行目の出力に `bind …/capability-lab -> /app` のように表示され、左側が `pwd` で確認した教材フォルダなら、意図したマウントです。別のフォルダが表示された場合は、そのコンテナで作業中のファイルを保存してから停止し、使いたいフォルダで `make up` を実行します。コンテナが見つからなければ、同じフォルダで `make up` の結果を確認します。

続いて、コンテナ内のPythonで教材を実行します。

```sh
docker exec capability-lab-jupyter python --version
docker exec -w /app capability-lab-jupyter python learning/statistics-ai/01-observations/observe.py
```

1行目はコンテナ内のPythonのバージョンを表示します。2行目は、コンテナ内で `/app` に移動して教材のPythonを実行します。**「測定1: 20 ℃、ずれ -2 g」「全体: 9 件、平均 +0.0 g」**が表示されたら完了です。ファイルが見つからない場合は、上のマウント元と、Mac側に教材一式があるかを確認します。

Notebookを使うときはMacのターミナルで `make jupyter` を実行すると、ブラウザで開けます。マウント先の `/app` 以下に保存した変更は手元のフォルダに残ります。GitHubにも残したい変更は、コミットして、1で認証した自分のリポジトリへプッシュします。作業を終えるときは保存してから `make down` でコンテナを停止します。

## 稼働確認記録（2026-12-26 JST）

Apple Silicon（arm64）、macOS 27.3.1、Git 2.54.0、Docker Desktop 4.103.0、Docker Engine 29.10.2。既存の `capability-lab-jupyter` は `capability-lab:hc08` を使い、教材フォルダを `/app` に読み書き可能でマウントしていた。コンテナ内の作業ディレクトリは `/app/notebooks`。Mac側の公開先は `127.0.0.1:8889`。

ローカル `main` の `fedf079` を、原本を退避してからGitHubの `main`（`2f7b4e8`）へfast-forwardした。同期の前後で同じコンテナが稼働し、Macから `/lab` はHTTP 302、認証済みの `/lab` と同期後のNotebook 7件の読み出しはHTTP 200。全7件のセル本文・実行番号・保存出力がJupyter APIとディスクで一致し、MacとコンテナでファイルのSHA-256も一致した。

実測した版はPython 3.13.16、JupyterLab 4.6.4、Jupyter Server 2.21.1、ipykernel 7.4.0。JupyterのAPIに `python3` カーネルが登録されており、NumPy 2.5.4とscikit-learn 1.9.1（`LinearSVC`、`SVC` を含む）のインポートが通った。既存コンテナのパッケージ版は同期後の `requirements.lock` の全項目と一致した。

既存環境を継続利用したため、イメージの再ビルド、コンテナの再起動、Notebookの再実行、ブラウザの表示と既存タブの未保存状態、クリーンクローンからの再現は今回の検収範囲外。停止中は `make up` → `make jupyter`、稼働中は `make jupyter`。終了時はNotebookを保存して `make down`。[MNIST実習の実行結果と保全記録](../learning/2026-12-26-mnist-svm-practice.md)

## 対話型実習の進め方

通常の学習はスマートフォンでも継続し、Macを使えるときに具体的な問いをコードで検証する。2026-12-26の実習では次の流れで環境準備から成果物の保存まで接続した。

- 学習担当が既存の進捗から実験の問いを選ぶ。Codexはローカル環境の整備・教材準備を担当する。
- Jupyterを主画面にし、本人がコード・入力・実行結果を確認して予想・変更・解釈する。ChatGPTのブラウザ側パネルで現在のNotebookを確認できる場合は画面共有の手間を省く。GUI操作支援が必要な場合のみその手段を使う。
- 実験後、Codexで出力付きNotebook・再現条件・必要な索引を既存のGitHub正本に保存し、担当が結果を確認する。本人の理解記録は非公開の学習記録に分ける。保存出力の確認だけで理解済みとは判定しない。

実例：[MNISTの実習](../learning/2026-12-26-mnist-svm-practice.md)・[SQLiteの読み取り一貫性](../learning/systems/2026-12-26-sqlite-read-consistency.md)。通常の実習では環境が稼働していれば再構築や再検証を繰り返さない。

## Mac以外で実行する場合

以下は環境ごとに置き換える箇所です。この教材で動作確認の記録があるのはApple Silicon Macです。Intel搭載のMacを使う場合は、公式手順で対応するDocker Desktopを確認し、同じ手順で動くか確かめてください。

- **Windows**では、[Docker DesktopのWSL 2統合](https://docs.docker.com/desktop/features/wsl/)を有効にしたLinuxディストリビューションを使います。そのLinux側でGitとMakeを用意し、教材をLinux側のホームフォルダにクローンします。以下の操作もWSLのターミナルで行います。
- **Linux**では、[Docker Engine](https://docs.docker.com/engine/install/)と、使っているディストリビューション向けのGit・Makeを用意します。Dockerが起動し、普段使うユーザーで `docker info` を実行できることを確認します。そのターミナルで教材をクローンします。
- どちらも、[手順3](#3-教材を置き実行環境を作る)の取得コマンドを使えます。取得したリポジトリのルートで `make up` を実行し、[手順4](#4-マウントとpythonを確かめる)でマウントとPythonを確認します。Notebookを開くときは `make jupyter` の代わりに、`docker logs capability-lab-jupyter` で表示される `http://127.0.0.1:8889/…` のトークン付きURLを、そのコンピューターのブラウザで開きます。URLのトークンはログインに使うため、共有しないでください。

[統計・AIの第1単元に進む](../learning/statistics-ai/01-observations/README.md) · [学習索引](../learning/README.md) · [詳しい再現手順](reproduce.md)
