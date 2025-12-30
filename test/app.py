# app.py - Flask 3.x compatible
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import sqlite3
from hash_utils import identity_fingerprint
from db import init_db, insert_identity, find_by_hash, list_all

app = Flask(__name__)
app.secret_key = "change-me-in-production"  # replace in real apps


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/enroll")
def enroll():
    name = request.form.get("name", "").strip()
    nid = request.form.get("national_id", "").strip()

    if not name or not nid:
        flash("Name and National ID are required.", "error")
        return redirect(url_for("home"))

    h = identity_fingerprint(name, nid)
    try:
        insert_identity(name, nid, h)
        flash("Enrollment saved.", "success")
        # Redirect to verify page to show the saved record
        return redirect(url_for("verify_page", hash=h))
    except sqlite3.IntegrityError:
        # UNIQUE constraint on hash likely triggered (same identity enrolled)
        flash("This identity (hash) is already enrolled.", "error")
        return redirect(url_for("verify_page", hash=h))
    except Exception as e:
        flash(f"Could not save: {e}", "error")
        return redirect(url_for("home"))


@app.get("/verify")
def verify_page():
    hash_hex = request.args.get("hash", "").strip()
    record = find_by_hash(hash_hex) if hash_hex else None
    return render_template("verify.html", hash_hex=hash_hex, record=record)


@app.get("/list")
def list_page():
    records = list_all()
    return render_template("list.html", records=records)


# Optional simple API for JSON access
@app.get("/api/records")
def api_records():
    data = [dict(r) for r in list_all()]
    return jsonify(data)


if __name__ == "__main__":
    # Initialize DB once on startup (Flask 3.x removed before_first_request)
    init_db()
    # You can set host="0.0.0.0" if needed for LAN access
    app.run(debug=True)