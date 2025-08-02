from flask import Flask, request, jsonify, redirect
from app.utils import generate_short_code, is_valid_url
from app.models import URL_DB, URLRecord

app = Flask(__name__)

@app.route('/')
def health_check():
    return jsonify({"status": "healthy", "service": "URL Shortener API"})

@app.route('/api/health')
def api_health():
    return jsonify({"status": "ok", "message": "URL Shortener API is running"})

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    url = data.get("url")

    if not url or not is_valid_url(url):
        return jsonify({"error": "Invalid URL"}), 400

    short_code = generate_short_code()
    while short_code in URL_DB:
        short_code = generate_short_code()

    record = URLRecord(url, short_code)
    URL_DB[short_code] = record

    return jsonify({
        "short_code": short_code,
        "short_url": f"http://localhost:5000/{short_code}"
    })

@app.route('/<short_code>', methods=['GET'])
def redirect_to_original(short_code):
    record = URL_DB.get(short_code)
    if not record:
        return jsonify({"error": "Short URL not found"}), 404

    record.clicks += 1
    return redirect(record.original_url)

@app.route('/api/stats/<short_code>', methods=['GET'])
def get_url_stats(short_code):
    record = URL_DB.get(short_code)
    if not record:
        return jsonify({"error": "Short URL not found"}), 404

    return jsonify(record.to_dict())
