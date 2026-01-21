from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import database

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'  # Change this in production!

# Initialize database on startup
database.init_db()

@app.route('/')
def index():
    """Home page - login screen"""
    return render_template('index.html')

@app.route('/start_game', methods=['POST'])
def start_game():
    """Start a new game - save username in session"""
    username = request.form.get('username', '').strip()
    if not username:
        return redirect(url_for('index'))
    
    session['username'] = username
    return redirect(url_for('game'))

@app.route('/game')
def game():
    """Game screen"""
    if 'username' not in session:
        return redirect(url_for('index'))
    return render_template('game.html', username=session['username'])

@app.route('/submit_score', methods=['POST'])
def submit_score():
    """Submit score to the database"""
    if 'username' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    data = request.get_json()
    score = data.get('score', 0)
    max_score = data.get('max_score', 700)
    username = session['username']
    
    database.save_score(username, score, max_score)
    
    return jsonify({
        'success': True,
        'message': 'Score saved successfully'
    })

@app.route('/leaderboard')
def leaderboard():
    """Leaderboard page"""
    scores = database.get_leaderboard(limit=10)
    return render_template('leaderboard.html', scores=scores)

@app.route('/logout')
def logout():
    """Logout and clear session"""
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
