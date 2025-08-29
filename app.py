from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import shortuuid

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///urls.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database model
class URL(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original_url = db.Column(db.String(500), nullable=False)
    short_url = db.Column(db.String(10), unique=True, nullable=False)

# Create database tables
with app.app_context():
    db.create_all()

# Endpoint to shorten a URL
@app.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    original_url = data.get('url')
    if not original_url:
        return jsonify({"error": "No URL provided"}), 400

    # Generate short ID
    short_id = shortuuid.uuid()[:6]

    # Save to DB
    new_url = URL(original_url=original_url, short_url=short_id)
    db.session.add(new_url)
    db.session.commit()

    return jsonify({"short_url": f"http://127.0.0.1:5000/{short_id}"})

# Endpoint to get all URLs
@app.route('/urls', methods=['GET'])
def get_urls():
    urls = URL.query.all()
    return jsonify([
        {"original_url": u.original_url, "short_url": f"http://127.0.0.1:5000/{u.short_url}"}
        for u in urls
    ])

# Optional: redirect from short URL to original URL
@app.route('/<short_id>')
def redirect_to_original(short_id):
    url = URL.query.filter_by(short_url=short_id).first()
    if url:
        return f"<h3>Redirect to: {url.original_url}</h3>"
        # In production, you could use: return redirect(url.original_url)
    else:
        return "URL not found", 404

if __name__ == "__main__":
    app.run(debug=True)
