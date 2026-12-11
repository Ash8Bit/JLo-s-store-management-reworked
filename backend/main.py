import os
import psycopg2

from dotenv import load_dotenv
from flask import Flask, jsonify, request, session
from flask_cors import CORS
from psycopg2.extras import RealDictCursor
from datetime import timedelta
from werkzeug.security import check_password_hash

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')

# Cookie setting for cross-site
#app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=14)
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_COOKIE_SECURE'] = False
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_PARTITIONED'] = True
#os.getenv('FLASK_ENV') == 'production'

#CORS(app, resources={r'/store/*': {'origins': '*'}}, supports_credentials=True)
CORS(app, supports_credentials=True, origins=['http://localhost:5173', 'http://127.0.0.1:5173'])

def get_db_connection():
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise RuntimeError("DATABASE_URL is not set!")
    return psycopg2.connect(database_url)

@app.route('/api/login', methods=['POST'])
def login():
    payload = request.get_json()
    username = payload.get('username')
    password = payload.get('password')
    remember_me = payload.get('rememberMe', False)

    if not username or not password:
        return jsonify({"error": "Email/username and password are required."}), 400
    
    conn = None
    user = []
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        cur.execute("SELECT username, role, password_hash FROM staffs WHERE LOWER(username) = LOWER(%s)", (username,))
        user = cur.fetchone()

        cur.close()

    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({'error': 'Database error'}), 500
    
    finally:
        if conn:
            conn.close()

    if not user or not check_password_hash(user['password_hash'], password):
        return jsonify({'error': 'Invalid username or password.'}), 401
    
    session.clear()
    session.permanent = remember_me
    session["user_name"] = user["username"]
    session["user_role"] = user["role"]

    return jsonify({
        'message': 'transmission successful',
        'user': {
            'name': user['username'], 
            'role': user['role']
        }
    }), 200



@app.route('/store/me', methods=['GET'])
def store_me():
    if 'user_name' not in session:
        return jsonify({'authenticated': False}), 401

    return jsonify({
        'authenticated': True,
        'user': {
            'name': session['user_name'],
            'role': session['user_role']
        }
    }), 200

@app.route('/store/logout', methods=['POST'])
def store_logout():
    session.clear()
    return jsonify({'message': 'Logged out successfully'}), 200

if __name__ == '__main__':
    app.run(debug=True)