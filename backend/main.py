import os
import psycopg2

from dotenv import load_dotenv
from flask import Flask, jsonify, request, session
from flask_cors import CORS
from psycopg2.extras import RealDictCursor
from datetime import timedelta
from werkzeug.security import check_password_hash

# load_dotenv()
# app = Flask(__name__)
# app.secret_key = os.getenv('SECRET_KEY')

# # Cookie setting for cross-site
# #app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=14)
# app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
# app.config['SESSION_COOKIE_SECURE'] = False
# app.config['SESSION_COOKIE_HTTPONLY'] = True
# app.config['SESSION_COOKIE_PARTITIONED'] = True
# #os.getenv('FLASK_ENV') == 'production'

# #CORS(app, resources={r'/store/*': {'origins': '*'}}, supports_credentials=True)
# CORS(app, supports_credentials=True, origins=['http://localhost:5173', 'http://127.0.0.1:5173'])
#this
load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days=14)
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "None"
app.config["SESSION_COOKIE_SECURE"] = True
#os.getenv("FLASK_ENV") == "production"

CORS(app, resources={r"/api/*": {"origins": "*"}}, supports_credentials=True)

def get_db_connection():
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise RuntimeError("DATABASE_URL is not set!")
    return psycopg2.connect(database_url)

@app.route('/api/login', methods=['GET', 'POST'])
def login():
    payload = request.get_json()
    username = payload.get('username')
    password = payload.get('password')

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
    session['user_name'] = user['username']
    session['user_role'] = user['role']
        
    return jsonify({
        'message': 'connection successfully established.'
    })
        
@app.route('/api/dashboard', methods=['GET'])
def dashboard():
    conn = None
    metrics = {}
    sales = []
    activities = []
    notices = 0
    
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        cur.execute("SELECT COUNT(*) AS result FROM inventory")
        metrics.setdefault('stocks', cur.fetchone()['result'])

        cur.execute("SELECT COUNT(*) AS result FROM orders")
        metrics.setdefault('orders', cur.fetchone()['result'])

        cur.execute("SELECT COUNT(*) AS result FROM customers")
        metrics.setdefault('customers', cur.fetchone()['result'])

        cur.execute("""
            SELECT EXTRACT(YEAR FROM ol.date_created)::INTEGER AS sale_year, 
            (SUM(ol.line_total) / 100000 * 100)::INTEGER AS total FROM order_line AS ol
            JOIN orders AS os ON os.id = ol.order_id WHERE os.status = 'COMPLETED' 
            GROUP BY sale_year LIMIT 5
        """)
        sales = cur.fetchall()

        cur.execute("SELECT type, message FROM activity_log")
        activities = cur.fetchall()

        cur.execute("SELECT COUNT(*) AS result FROM staff_notice")
        notices = cur.fetchone()['result']

        cur.close()
    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({'error': 'Database error'}), 500
    
    finally:
        if conn:
            conn.close()

    return jsonify({
        'message': 'connection successfully established.',
        'userName': session['user_name'],
        'userRole': session['user_role'],
        'metrics': metrics,
        'sales': sales,
        'activities': activities,
        'notices': notices
    })

@app.route('/api/inventory', methods=['POST', 'GET', 'PUT', 'DELETE'])
def inventory():
    conn = None
    metrics = {}
    items = []
    notices = 0
    payload = request.get_json(silent=True) or {}

    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        if request.method == 'GET':        
            cur.execute("SELECT COUNT(*) AS result FROM inventory WHERE status = 'INSTOCK'")
            metrics.setdefault('instock', cur.fetchone()['result'])
    
            cur.execute("SELECT COUNT(*) AS result FROM inventory WHERE status = 'OUTSTOCK'")
            metrics.setdefault('outstock', cur.fetchone()['result'])
    
            cur.execute("SELECT COUNT(*) AS result FROM inventory WHERE status = 'LOWSTOCK'")
            metrics.setdefault('lowstock', cur.fetchone()['result'])
    
            cur.execute("SELECT COUNT(*) AS result FROM inventory")
            metrics.setdefault('all', cur.fetchone()['result'])
    
            cur.execute("SELECT * FROM inventory")
            items = cur.fetchall()
    
            cur.execute("SELECT COUNT(*) AS result FROM staff_notice")
            notices = cur.fetchone()['result']
    
            return jsonify({
                'message': 'connection successfully established.',
                'userName': session['user_name'],
                'userRole': session['user_role'],
                'metrics': metrics,
                'list': items,
                'notices': notices
            }), 200

        elif request.method == 'POST':
            # case 1: user choose to filter
            if 'option' in payload:
                filter_option = payload.get('option', 'all')
                if filter_option != 'all':
                    cur.execute("""SELECT id, name, quantity_in_hand, status FROM inventory 
                        WHERE status = %s
                    """, (filter_option.upper(),))
                else:
                    cur.execute("SELECT id, name, quantity_in_hand, status FROM inventory")
    
                items = cur.fetchall()
                return jsonify({
                    'message': 'Items sorted succesfully.',
                    'list': items or None
                }), 200

            # casae 2: user choose to create
            new_items = payload.get('items')
            for item in new_items:
                quantity = item['quantity']
                threshold = item['stock_threshold']
                status = 'OUTSTOCK' if  quantity == 0 else ('LOWSTOCK' if quantity <= threshold else 'INSTOCK')

                cur.execute("""
                    INSERT INTO inventory (name, category, type, quantity_in_hand, rental_price, selling_price, item_threshold, status) 
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    item['item_name'],
                    item['category'],
                    item['type'],
                    quantity,
                    item['rental_price'],
                    item['selling_price'],
                    threshold,
                    status
                ))
            conn.commit()
            return jsonify({
                'message': 'Items added succesfully.'
            }), 200

        elif request.method == 'PUT':
            item = payload.get('items')
            item_id = item['id']
            quantity = item['quantity']
            threshold = item['stock_threshold']
            status = 'OUTSTOCK' if  quantity == 0 else ('LOWSTOCK' if quantity <= threshold else 'INSTOCK')

            if not item_id:
                return jsonify({'error': 'Item ID is required'}), 400
            
            cur.execute("""
                UPDATE inventory 
                SET name = %s, category = %s, type = %s, quantity_in_hand = %s, rental_price = %s, selling_price = %s, item_threshold = %s, status = %s
                WHERE id = %s
            """, (
                item['item_name'],
                item['category'],
                item['type'],
                quantity,
                item['rental_price'],
                item['selling_price'],
                threshold,
                status,
                item_id
            ))

            conn.commit()
            return jsonify({'message': 'Item updated successfully'}), 200
        else:
            item_id = payload.get('item_id')
            if not item_id:
                return jsonify({'error': 'Item ID is required'}), 400

            cur.execute("DELETE FROM inventory WHERE id = %s", (item_id,))
            conn.commit()
            return jsonify({
                'message': 'Item deleted successfully.',
            }), 200

    except psycopg2.Error as e:
        if conn:
            conn.rollback()
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({'error': 'Database error'}), 500
    
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()

@app.route('/api/orders&rentals', methods=['POST', 'GET'])
def orders_rentals():
    conn = None
    metrics = {}
    notices = 0
    orders = []
    payload = request.get_json(silent=True) or {}

    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        if request.method == 'GET':
            cur.execute("""
                SELECT COUNT(*) AS result FROM order_line AS ol JOIN orders AS os
                ON os.id = ol.order_id WHERE status = 'COMPLETED'
            """)
            metrics.setdefault('completed', cur.fetchone()['result'])

            cur.execute("""
                SELECT COUNT(*) AS result FROM order_line AS ol JOIN orders AS os
                ON os.id = ol.order_id WHERE status = 'PENDING'
            """)
            metrics.setdefault('pending', cur.fetchone()['result'])

            cur.execute("""
                SELECT COUNT(*) AS result FROM order_line AS ol JOIN orders AS os
                ON os.id = ol.order_id WHERE status = 'DUE'
            """)
            metrics.setdefault('due', cur.fetchone()['result'])

            cur.execute("SELECT COUNT(*) AS result FROM orders")
            metrics.setdefault('orders', cur.fetchone()['result'])

            cur.execute("""
                SELECT ol.order_id, ol.inventory_id, i.type, os.status FROM order_line AS ol
                JOIN orders AS os ON os.id = ol.order_id
                JOIN inventory AS i ON i.id = inventory_id
            """)
            orders = cur.fetchall()

            cur.execute("SELECT COUNT(*) AS result FROM staff_notice")
            notices = cur.fetchone()['result']

            return jsonify({
                'message': 'connection successfully established.',
                'userName': session['user_name'],
                'userRole': session['user_role'],
                'metrics': metrics,
                'orders': orders or None,
                'notices': notices
            })

        else:
            if 'option' in payload:
                filter_option = payload.get('option', 'all')

                if filter_option == 'due':
                    cur.execute("""
                        SELECT c.id, c.name, c.contacts, c.total_spent, c.status FROM orders AS os
                        JOIN customers AS c ON c.id = os.customer_id WHERE os.status = 'DUE'
                    """)
                elif filter_option != 'all':
                    cur.execute("""
                        SELECT ol.order_id, ol.inventory_id, i.type, os.status FROM order_line AS ol
                        JOIN orders AS os ON os.id = ol.order_id
                        JOIN inventory AS i ON i.id = inventory_id WHERE os.status = %s
                    """, (filter_option.upper(),))
                else:
                    cur.execute("""
                        SELECT ol.order_id, ol.inventory_id, i.type, os.status FROM order_line AS ol
                        JOIN orders AS os ON os.id = ol.order_id
                        JOIN inventory AS i ON i.id = inventory_id
                    """)

                orders = cur.fetchall()                
                return jsonify({
                    'message': 'Items sorted succesfully.',
                    'orders': orders or None
                }), 200
    except psycopg2.Error as e:
        if conn:
            conn.rollback()
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({'error': 'Database error'}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()

@app.route('/api/customers', methods=['POST', 'GET'])
def customers():
    conn = None
    metrics = {}
    notices = 0
    customers = []
    payload = request.get_json(silent=True) or {}

    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        if request.method == 'GET':
            cur.execute("SELECT COUNT(*) AS result FROM customers WHERE status = 'ACTIVE'")
            metrics.setdefault('active', cur.fetchone()['result'])
    
            cur.execute("SELECT COUNT(*) AS result FROM customers WHERE status = 'INACTIVE'")
            metrics.setdefault('inactive', cur.fetchone()['result'])
    
            cur.execute("SELECT COUNT(*) AS result FROM customers")
            metrics.setdefault('customers', cur.fetchone()['result'])
    
            cur.execute("SELECT id, name, contacts, total_spent, status FROM customers")
            customers = cur.fetchall()
    
            cur.execute("SELECT COUNT(*) AS result FROM staff_notice")
            notices = cur.fetchone()['result']

            return jsonify({
                'message': 'connection successfully established.',
                'userName': session['user_name'],
                'userRole': session['user_role'],
                'metrics': metrics,
                'customers': customers or None,
                'notices': notices
            })

        else:
            if 'option' in payload:
                filter_option = payload.get('option', 'all')
                print(filter_option)

                if filter_option != 'all':
                    cur.execute("""
                        SELECT id, name, contacts, total_spent, status 
                        FROM customers WHERE status = %s
                    """, (filter_option.upper(),))
                else:
                    cur.execute("SELECT id, name, contacts, total_spent, status FROM customers")

                customers = cur.fetchall()                
                print(len(customers))
                return jsonify({
                    'message': 'Customers sorted succesfully.',
                    'customers': customers or None
                }), 200
    except psycopg2.Error as e:
        if conn:
            conn.rollback()
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({'error': 'Database error'}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()

@app.route('/api/reports', methods=['GET'])
def reports():
    conn = None
    metrics = {}
    category = []
    type = []
    notices = 0
    alerts = []

    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        cur.execute("""
            SELECT SUM(ol.line_total) AS result FROM order_line AS ol
            JOIN orders AS os ON os.id = ol.order_id WHERE os.status = 'COMPLETED'
        """)
        metrics.setdefault('revenue', cur.fetchone()['result'])

        cur.execute("""
            SELECT SUM(ol.line_total) AS result FROM order_line AS ol
            JOIN orders AS os ON os.id = ol.order_id WHERE os.status = 'PENDING'
        """)
        metrics.setdefault('recievables', cur.fetchone()['result'])

        cur.execute("SELECT SUM(selling_price) AS result FROM inventory")
        metrics.setdefault('stocks', cur.fetchone()['result'])

        cur.execute("""
            SELECT i.category, (SUM(ol.line_total) / 100000 * 100)::INTEGER AS result from order_line AS ol
            JOIN inventory AS i ON i.id = ol.inventory_id
            JOIN orders AS os ON os.id = ol.order_id
            WHERE os.status = 'COMPLETED' GROUP BY i.category;
        """)
        category = cur.fetchall()

        cur.execute("""
            SELECT i.type, (SUM(ol.line_total) / 100000 * 100)::INTEGER AS result from order_line AS ol
            JOIN inventory AS i ON i.id = ol.inventory_id
            JOIN orders AS os ON os.id = ol.order_id
            WHERE os.status = 'COMPLETED' GROUP BY i.type ORDER BY i.type DESC
        """)
        type = cur.fetchall()

        cur.execute("SELECT title, message FROM staff_notice")
        alerts = cur.fetchall()

        cur.execute("SELECT COUNT(*) AS result FROM staff_notice")
        notices = cur.fetchone()['result']

        return jsonify({
            'message': 'connection successfully established.',
            'userName': session['user_name'],
            'userRole': session['user_role'],
            'metrics': metrics,
            'category': category,
            'type': type,
            'alerts': alerts or None,
            'notices': notices
        })
    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({'error': 'Database error'}), 500

    finally:
        if conn:
            conn.close()

@app.route('/api/staffs', methods=['POST', 'GET'])
def staffs():
    conn = None
    metrics = {}
    notices = 0
    staffs = []
    payload = request.get_json(silent=True) or {}

    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        if request.method == 'GET':
            cur.execute("SELECT COUNT(*) AS result FROM staffs WHERE status = 'ACTIVE'")
            metrics.setdefault('active', cur.fetchone()['result'])

            cur.execute("SELECT COUNT(*) AS result FROM staffs WHERE status = 'INACTIVE'")
            metrics.setdefault('inactive', cur.fetchone()['result'])

            cur.execute("SELECT COUNT(*) AS result FROM staffs")
            metrics.setdefault('staffs', cur.fetchone()['result'])
            
            cur.execute("SELECT id, name, contacts, status FROM staffs")
            staffs = cur.fetchall()

            cur.execute("SELECT COUNT(*) AS result FROM staff_notice")
            notices = cur.fetchone()['result']
            return jsonify({
                'message': 'connection successfully established.',
                'userName': session['user_name'],
                'userRole': session['user_role'],
                'metrics': metrics,
                'staffs': staffs or None,
                'notices': notices
            })

        else:
            if 'option' in payload:
                filter_option = payload.get('option', 'all')
                print(filter_option)

                if filter_option != 'all':
                    cur.execute("SELECT id, name, contacts, status FROM staffs WHERE status = %s", (filter_option.upper(),))
                else:
                    cur.execute("SELECT id, name, contacts, status FROM staffs")

                staffs = cur.fetchall()                
                print(len(staffs))
                return jsonify({
                    'message': 'Staffs sorted succesfully.',
                    'staffs': staffs or None
                }), 200
    except psycopg2.Error as e:
        if conn:
            conn.rollback()
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({'error': 'Database error'}), 500

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()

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