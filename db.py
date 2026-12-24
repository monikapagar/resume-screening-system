"""SQLite storage for jobs and candidates."""
import sqlite3
from contextlib import closing

import pandas as pd

PATH = "screening.db"

def init():
    with closing(sqlite3.connect(PATH)) as con, con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY, title TEXT, description TEXT,
            UNIQUE (title, description));
        CREATE TABLE IF NOT EXISTS candidates (
            id INTEGER PRIMARY KEY, job_id INTEGER REFERENCES jobs(id),
            filename TEXT, score REAL, matched TEXT, missing TEXT,
            UNIQUE (job_id, filename));""")

def add_job(title, description):
    with closing(sqlite3.connect(PATH)) as con, con:
        con.execute("INSERT OR IGNORE INTO jobs (title, description) VALUES (?, ?)",
                    (title, description))
        return con.execute("SELECT id FROM jobs WHERE title = ? AND description = ?",
                           (title, description)).fetchone()[0]

def save_candidate(job_id, filename, score, matched, missing):
    with closing(sqlite3.connect(PATH)) as con, con:
        con.execute("INSERT OR REPLACE INTO candidates "
                    "(job_id, filename, score, matched, missing) VALUES (?, ?, ?, ?, ?)",
                    (job_id, filename, score, ", ".join(matched), ", ".join(missing)))

def results():
    with closing(sqlite3.connect(PATH)) as con:
        return pd.read_sql(
            "SELECT j.title AS job, c.filename, c.score, c.matched, c.missing "
            "FROM candidates c JOIN jobs j ON j.id = c.job_id "
            "ORDER BY j.title, c.score DESC", con)
