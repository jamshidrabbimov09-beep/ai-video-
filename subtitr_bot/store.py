"""Baza: kanaldagi videolar ro'yxati va tayyor subtitrlar (SQLite)."""
import sqlite3
import time
from pathlib import Path

import names

_SCHEMA = """
CREATE TABLE IF NOT EXISTS videos (
  chat_id INTEGER, msg_id INTEGER, file_name TEXT, caption TEXT,
  title TEXT, title_norm TEXT, alt_title_norm TEXT, season INTEGER, episode INTEGER,
  size INTEGER, ext TEXT, date INTEGER,
  PRIMARY KEY (chat_id, msg_id)
);
CREATE TABLE IF NOT EXISTS done (
  chat_id INTEGER, msg_id INTEGER, srt_path TEXT, out_chat INTEGER, out_msg INTEGER, created INTEGER,
  PRIMARY KEY (chat_id, msg_id)
);
"""


class Store:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(path), check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript(_SCHEMA)

    def add_video(self, chat_id, msg_id, file_name, caption, size, date):
        cap_title, cap_s, cap_e = names.parse(caption or "")
        fn_title, fn_s, fn_e = names.parse(file_name or "")
        # Izoh (caption) asosiy: sen yozgan nom. Fayl nomi esa qo'shimcha nom sifatida saqlanadi.
        title = cap_title or fn_title
        season = cap_s if cap_s is not None else fn_s
        episode = cap_e if cap_e is not None else fn_e
        ext = (Path(file_name).suffix.lower().lstrip(".") if file_name else "") or "?"
        self.db.execute(
            "INSERT OR REPLACE INTO videos VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
            (chat_id, msg_id, file_name, caption, title, names.norm(title),
             names.norm(fn_title) if fn_title and names.norm(fn_title) != names.norm(title) else None,
             season, episode, size, ext, date),
        )
        self.db.commit()
        return self.get(chat_id, msg_id)

    def get(self, chat_id, msg_id):
        return self.db.execute("SELECT * FROM videos WHERE chat_id=? AND msg_id=?", (chat_id, msg_id)).fetchone()

    def all_titles(self):
        """{normallashtirilgan nom: ko'rsatiladigan nom}"""
        out = {}
        for r in self.db.execute("SELECT title, title_norm, alt_title_norm FROM videos"):
            if r["title_norm"]:
                out.setdefault(r["title_norm"], r["title"])
            if r["alt_title_norm"]:
                out.setdefault(r["alt_title_norm"], r["title"])
        return out

    def find(self, title_norm, episode, season=None):
        names_ = [title_norm] if isinstance(title_norm, str) else [n for n in title_norm if n]
        ph = ",".join("?" * len(names_))
        q = f"SELECT * FROM videos WHERE (title_norm IN ({ph}) OR alt_title_norm IN ({ph})) AND episode=?"
        args = names_ + names_ + [episode]
        if season is not None:
            q += " AND (season=? OR season IS NULL)"
            args.append(season)
        return self.db.execute(q + " ORDER BY date", args).fetchall()

    def duplicates_of(self, row):
        if row["episode"] is None:
            return []
        return [r for r in self.find([row["title_norm"], row["alt_title_norm"]], row["episode"], row["season"])
                if r["msg_id"] != row["msg_id"] or r["chat_id"] != row["chat_id"]]

    def series_list(self):
        return self.db.execute(
            "SELECT title, COUNT(*) n, MIN(episode) a, MAX(episode) b FROM videos GROUP BY title_norm ORDER BY title"
        ).fetchall()

    def count(self):
        return self.db.execute("SELECT COUNT(*) FROM videos").fetchone()[0]

    def max_msg_id(self, chat_id):
        r = self.db.execute("SELECT MAX(msg_id) FROM videos WHERE chat_id=?", (chat_id,)).fetchone()
        return r[0] or 0

    def mark_done(self, chat_id, msg_id, srt_path, out_chat=None, out_msg=None):
        self.db.execute("INSERT OR REPLACE INTO done VALUES (?,?,?,?,?,?)",
                        (chat_id, msg_id, str(srt_path), out_chat, out_msg, int(time.time())))
        self.db.commit()

    def get_done(self, chat_id, msg_id):
        return self.db.execute("SELECT * FROM done WHERE chat_id=? AND msg_id=?", (chat_id, msg_id)).fetchone()
