# bns-github-repo

## CLI タスク管理ツール

このリポジトリには、Python 3 標準ライブラリのみを使う単一ファイルの ToDo 管理 CLI `task.py` が含まれています。依存関係を持たず、追加・一覧・完了・削除の基本操作をすぐに利用できるため、ローカルで手軽にタスクを管理できます。

## 必要環境

- Python 3

`task.py` は標準ライブラリのみで動作するため、追加のインストールは不要です。

## 使い方

### 1. タスクを追加する

```bash
python3 task.py add "牛乳を買う"
```

### 2. タスク一覧を表示する

```bash
python3 task.py list
```

### 3. タスクを完了にする

```bash
python3 task.py done 1
```

### 4. タスクを削除する

```bash
python3 task.py delete 1
```

## 実行例

以下は `add` → `list` → `done` → `list` → `delete` → `list` の流れを示す実行例です。

```bash
$ python3 task.py add "牛乳を買う"
追加しました: 1  牛乳を買う

$ python3 task.py list
1  [ ]  牛乳を買う

$ python3 task.py done 1
完了にしました: 1  牛乳を買う

$ python3 task.py list
1  [x]  牛乳を買う

$ python3 task.py delete 1
削除しました: 1  牛乳を買う

$ python3 task.py list
タスクはありません
```

## データの保存先

タスクデータは既定では `~/.bns_tasks.json` に保存されます。保存先を変更したい場合は、環境変数 `BNS_TASKS_FILE` を指定してください。

```bash
BNS_TASKS_FILE=/tmp/bns_tasks.json python3 task.py list
```

## 開発の背景

この成果物は、GitHub Issues の #1 調査、#2 要件、#6 計画、そして #3 / #5 / #4 の小タスクを起点とした issue-driven 開発の演習として作成されています。各タスクを分解し、要件を明確化しながら実装を進めることで、協働的な開発フローを体験するための資料として整備しています。
