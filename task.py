#!/usr/bin/env python3
"""シンプルな CLI タスク管理ツール (依存ゼロ / Python 標準ライブラリのみ)。

データ層: ~/.bns_tasks.json の読み書きと id 採番。
環境変数 BNS_TASKS_FILE で保存先を上書き可能。
"""
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path


def tasks_file() -> Path:
    override = os.environ.get("BNS_TASKS_FILE")
    if override:
        return Path(override)
    return Path.home() / ".bns_tasks.json"


def load_tasks() -> list:
    path = tasks_file()
    if not path.exists():
        return []
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        print(f"エラー: タスクファイルを読み込めません ({path}): {e}", file=sys.stderr)
        sys.exit(1)
    if not isinstance(data, list):
        print(f"エラー: タスクファイルの形式が不正です ({path})", file=sys.stderr)
        sys.exit(1)
    return data


def save_tasks(tasks: list) -> None:
    path = tasks_file()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)
        f.write("\n")


def next_id(tasks: list) -> int:
    return max((t["id"] for t in tasks), default=0) + 1


def cmd_add(title: str) -> int:
    tasks = load_tasks()
    task = {
        "id": next_id(tasks),
        "title": title,
        "done": False,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"追加しました: {task['id']}  {title}")
    return 0


def cmd_list() -> int:
    tasks = load_tasks()
    if not tasks:
        print("タスクはありません")
        return 0
    for t in tasks:
        mark = "[x]" if t.get("done") else "[ ]"
        print(f"{t['id']}  {mark}  {t['title']}")
    return 0
