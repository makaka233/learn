"""第一课：用 Python 和 SQLite 保存一张学习清单。"""

from pathlib import Path
import sqlite3


DATABASE = Path(__file__).with_name("learning.db")
TOPICS = ["Python 基础", "数据库基础", "强化学习基础", "深度强化学习"]


def main():
    with sqlite3.connect(DATABASE) as connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS topics ("
            "id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE)"
        )
        connection.executemany(
            "INSERT OR IGNORE INTO topics (name) VALUES (?)",
            [(topic,) for topic in TOPICS],
        )
        rows = connection.execute(
            "SELECT id, name FROM topics ORDER BY id"
        ).fetchall()

    print("学习清单：")
    for number, name in rows:
        print(f"{number}. {name}")
    print(f"已保存到：{DATABASE}")


if __name__ == "__main__":
    main()
