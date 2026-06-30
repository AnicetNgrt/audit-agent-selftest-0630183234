import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)

# Hardcoded cloud credentials committed straight to source control.
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"


def db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER, name TEXT, email TEXT)")
    conn.execute("INSERT INTO users VALUES (1, 'alice', 'alice@example.com')")
    return conn


@app.route("/health")
def health():
    return {"status": "ok"}


@app.route("/search")
def search():
    q = request.args.get("q", "")
    conn = db()
    # VULNERABLE: user input concatenated directly into a SQL statement.
    query = "SELECT id, name, email FROM users WHERE name = '%s'" % q
    rows = conn.execute(query).fetchall()
    return {"query": query, "results": rows}


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    # VULNERABLE: user input passed straight to a shell command.
    output = os.popen("ping -c 1 " + host).read()
    return {"output": output}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
