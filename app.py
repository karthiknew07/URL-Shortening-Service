import string, random
from urllib.parse import urlparse
from flask import Flask, request, jsonify, redirect
from models import db, ShortURL

# app setup
app = Flask(__name__)

# database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# initialize db with app
db.init_app(app)

# helpers
def is_valid_url(u: str) -> bool:
    try:
        p = urlparse(u)
        return p.scheme in ("http", "https") and bool(p.netloc)
    except Exception:
        return False

def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length))

def unique_code():
    code = generate_short_code()
    while ShortURL.query.filter_by(short_code=code).first():
        code = generate_short_code()
    return code

# Root endpoint
@app.route("/")
def index():
    return jsonify({"message": "URL Shortener API. Use /shorten endpoint."})

# create short URL
@app.route("/shorten", methods=["POST"])
def create_short_url():
    data = request.get_json(silent=True) or {}
    url = data.get("url", "").strip()
    if not url:
        return jsonify({"error": "URL is required"}), 400
    if not is_valid_url(url):
        return jsonify({"error": "Invalid URL. Use http(s):// and a valid host."}), 400

    short_url = ShortURL(url=url, short_code=unique_code())
    db.session.add(short_url)
    db.session.commit()
    return jsonify(short_url.to_dict()), 201

# retrieve original URL (+ increment access count)
@app.route("/shorten/<string:short_code>", methods=["GET"])
def get_original_url(short_code):
    rec = ShortURL.query.filter_by(short_code=short_code).first()
    if not rec:
        return jsonify({"error": "Short code not found"}), 404
    rec.access_count += 1
    db.session.commit()
    return jsonify(rec.to_dict()), 200

# Update Short URL (Replace destination)
@app.route("/shorten/<string:short_code>", methods=["PUT"])
def update_short_url(short_code):
    data = request.get_json(silent=True) or {}
    url = data.get("url", "").strip()
    if not url:
        return jsonify({"error": "URL is required"}), 400
    if not is_valid_url(url):
        return jsonify({"error": "Invalid URL. Use http(s):// and a valid host."}), 400

    rec = ShortURL.query.filter_by(short_code=short_code).first()
    if not rec:
        return jsonify({"error": "Short URL not found"}), 404
    rec.url = url
    db.session.commit()
    return jsonify(rec.to_dict()), 200

# Delete Short URL
@app.route("/shorten/<string:short_code>", methods=["DELETE"])
def delete_short_url(short_code):
    rec = ShortURL.query.filter_by(short_code=short_code).first()
    if not rec:
        return jsonify({"error": "Short URL not found"}), 404
    db.session.delete(rec)
    db.session.commit()
    return "", 204

# Get stats
@app.route("/shorten/<string:short_code>/stats", methods=["GET"])
def get_stats(short_code):
    rec = ShortURL.query.filter_by(short_code=short_code).first()
    if not rec:
        return jsonify({"error": "Short URL not found"}), 404
    return jsonify(rec.to_dict()), 200

# Entrypoint
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)