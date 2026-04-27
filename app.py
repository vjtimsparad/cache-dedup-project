import os
import hashlib
from collections import defaultdict
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

BUCKET_SIZE = 10

def get_file_hash(filepath):
    hasher = hashlib.md5()
    with open(filepath, 'rb') as f:
        hasher.update(f.read())
    return hasher.hexdigest()

def get_bucket(hash_value):
    return int(hash_value, 16) % BUCKET_SIZE

def find_duplicates():
    buckets = defaultdict(list)

    for file in os.listdir(UPLOAD_FOLDER):
        path = os.path.join(UPLOAD_FOLDER, file)
        if os.path.isfile(path):
            h = get_file_hash(path)
            b = get_bucket(h)
            buckets[b].append(path)

    duplicates = []

    for bucket in buckets.values():
        seen = {}
        for file in bucket:
            h = get_file_hash(file)
            if h in seen:
                duplicates.append((file, seen[h]))
            else:
                seen[h] = file

    return duplicates

def delete_duplicates():
    duplicates = find_duplicates()
    deleted = []

    for dup, orig in duplicates:
        os.remove(dup)
        deleted.append(os.path.basename(dup))

    return deleted

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    files = request.files.getlist("files")
    for file in files:
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

    duplicates = find_duplicates()
    return render_template("index.html", duplicates=duplicates)

@app.route("/delete", methods=["POST"])
def delete():
    deleted = delete_duplicates()
    return render_template("index.html", deleted=deleted)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
