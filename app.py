from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from models import fetchall, fetchone, execute
from config import SECRET_KEY
from flask_bcrypt import Bcrypt
app = Flask(__name__)
app.secret_key = SECRET_KEY
bcrypt = Bcrypt(app)
MOOD_KEYWORDS = {
    'happy': ['happy','joy','glad','excited','cheerful','yay','good'],
    'sad': ['sad','down','depressed','unhappy','lonely','lost','cry'],
    'angry': ['angry','mad','furious','annoyed','hate','fuming'],
    'relaxed': ['calm','relaxed','peace','breathe','zen','chill'],
    'romantic': ['love','romantic','crush','darling','miss you']
}
def detect_mood(text):
    text_lower = text.lower()
    scores = {}
    for mood, keys in MOOD_KEYWORDS.items():
        scores[mood] = sum(1 for k in keys if k in text_lower)
    detected = max(scores, key=lambda k: scores[k])
    if scores[detected] == 0:
        return 'relaxed'
    return detected
@app.route('/')
def index():
    moods = fetchall("SELECT * FROM moods")
    return render_template('index.html', moods=moods)
@app.route('/analyze', methods=['POST'])
def analyze():
    text = request.form.get('text') or ''
    mood = detect_mood(text)
    mood_row = fetchone("SELECT * FROM moods WHERE name=%s", (mood,))
    songs = fetchall("SELECT * FROM songs WHERE mood_id=%s", (mood_row['id'],))
    quotes = fetchall("SELECT * FROM quotes WHERE mood_id=%s", (mood_row['id'],))
    execute("INSERT INTO logs (user_text, detected_mood) VALUES (%s,%s)", (text, mood))
    return render_template('results.html', mood=mood_row, songs=songs, quotes=quotes, text=text)
@app.route('/admin/login', methods=['GET','POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = fetchone("SELECT * FROM users WHERE username=%s", (username,))
        if not user:
            flash('No such user','danger'); return redirect(url_for('admin_login'))
        stored = user['password']
        try:
            if bcrypt.check_password_hash(stored, password):
                session['admin'] = username; return redirect(url_for('admin_dashboard'))
        except Exception:
            if stored == password:
                new_hash = bcrypt.generate_password_hash(password).decode()
                execute("UPDATE users SET password=%s WHERE id=%s", (new_hash, user['id']))
                session['admin'] = username; return redirect(url_for('admin_dashboard'))
        flash('Invalid credentials','danger'); return redirect(url_for('admin_login'))
    return render_template('login.html')
def admin_required(fn):
    from functools import wraps
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if 'admin' not in session:
            return redirect(url_for('admin_login'))
        return fn(*args, **kwargs)
    return wrapper
@app.route('/admin/logout')
def admin_logout():
    session.pop('admin', None); return redirect(url_for('admin_login'))
@app.route('/admin')
@admin_required
def admin_dashboard():
    moods = fetchall("SELECT * FROM moods")
    logs = fetchall("SELECT * FROM logs ORDER BY created_at DESC LIMIT 50")
    return render_template('admin_dashboard.html', moods=moods, logs=logs)
@app.route('/admin/moods')
@admin_required
def admin_moods():
    moods = fetchall("SELECT * FROM moods")
    return render_template('admin_moods.html', moods=moods)
@app.route('/admin/moods/add', methods=['POST'])
@admin_required
def add_mood():
    name = request.form.get('name'); desc = request.form.get('description'); color = request.form.get('theme_color') or '#fff'
    execute("INSERT INTO moods (name, description, theme_color) VALUES (%s,%s,%s)", (name,desc,color))
    flash('Mood added','success'); return redirect(url_for('admin_moods'))
@app.route('/admin/moods/delete/<int:id>')
@admin_required
def delete_mood(id):
    execute("DELETE FROM moods WHERE id=%s", (id,)); flash('Mood deleted','success'); return redirect(url_for('admin_moods'))
@app.route('/admin/songs')
@admin_required
def admin_songs():
    songs = fetchall("SELECT s.*, m.name as mood_name FROM songs s JOIN moods m ON s.mood_id=m.id")
    moods = fetchall("SELECT * FROM moods")
    return render_template('admin_songs.html', songs=songs, moods=moods)
@app.route('/admin/songs/add', methods=['POST'])
@admin_required
def add_song():
    mood_id = request.form.get('mood_id'); title = request.form.get('title'); artist = request.form.get('artist'); url = request.form.get('url')
    execute("INSERT INTO songs (mood_id, title, artist, url) VALUES (%s,%s,%s,%s)", (mood_id,title,artist,url))
    flash('Song added','success'); return redirect(url_for('admin_songs'))
@app.route('/admin/songs/delete/<int:id>')
@admin_required
def delete_song(id):
    execute("DELETE FROM songs WHERE id=%s", (id,)); flash('Song deleted','success'); return redirect(url_for('admin_songs'))
@app.route('/admin/quotes')
@admin_required
def admin_quotes():
    quotes = fetchall("SELECT q.*, m.name as mood_name FROM quotes q JOIN moods m ON q.mood_id=m.id")
    moods = fetchall("SELECT * FROM moods")
    return render_template('admin_quotes.html', quotes=quotes, moods=moods)
@app.route('/admin/quotes/add', methods=['POST'])
@admin_required
def add_quote():
    mood_id = request.form.get('mood_id'); quote = request.form.get('quote'); author = request.form.get('author')
    execute("INSERT INTO quotes (mood_id, quote, author) VALUES (%s,%s,%s)", (mood_id,quote,author))
    flash('Quote added','success'); return redirect(url_for('admin_quotes'))
@app.route('/admin/quotes/delete/<int:id>')
@admin_required
def delete_quote(id):
    execute("DELETE FROM quotes WHERE id=%s", (id,)); flash('Quote deleted','success'); return redirect(url_for('admin_quotes'))
@app.route('/api/moods')
def api_moods():
    moods = fetchall("SELECT * FROM moods"); return jsonify(moods)
if __name__ == '__main__':
    app.run(debug=True, port=5000)
