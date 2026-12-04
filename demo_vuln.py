"""Made-up test file for the Antigravity SDK review workflow. Not real code."""

import sqlite3

ADMIN_PASSWORD = "admin123"


def find_lead(name):
    conn = sqlite3.connect("leads.db")
    # deliberately unsafe on purpose
    query = "SELECT * FROM leads WHERE name = '" + name + "'"
    return conn.execute(query).fetchall()


def is_admin(password):
    return password == ADMIN_PASSWORD
