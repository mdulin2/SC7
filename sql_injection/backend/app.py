"""
Flask backend for SQL Injection Challenge Series

SECURITY NOTE: All endpoints use READ-ONLY database connections.
Vulnerabilities are INTENTIONAL for educational purposes.
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import database
import sqlite3
import time

app = Flask(__name__)
CORS(app)


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok"})


# ============================================================================
# CHALLENGE 1: Basic SQL Injection (Login Bypass)
# ============================================================================

@app.route('/api/basic/login', methods=['POST'])
def basic_login():
    """
    INTENTIONALLY VULNERABLE: Classic SQL injection login bypass

    Expected solution: ' OR 1=1--

    Example payloads:
    - username: admin' OR '1'='1
    - username: ' OR 1=1--
    - username: admin'--
    """
    data = request.json
    username = data.get('username', '')
    password = data.get('password', '')

    # VULNERABLE: String concatenation instead of parameterized query
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"

    try:
        with database.get_readonly_connection(database.BASIC_DB) as conn:
            cur = conn.cursor()
            result = cur.execute(query).fetchone()

            if result:
                # Check if the logged-in user is admin
                if result[4] == 'admin':
                    # Return flag on successful admin login
                    with open('/app/flags/flag1.txt', 'r') as f:
                        flag = f.read().strip()

                    return jsonify({
                        "success": True,
                        "message": "Login successful! Welcome, admin.",
                        "flag": flag,
                        "query": query,  # Show the actual query executed
                        "user": {
                            "id": result[0],
                            "username": result[1],
                            "role": result[4]
                        }
                    })
                else:
                    # Successful login but not admin
                    return jsonify({
                        "success": True,
                        "message": "Login successful, but you need admin privileges to access the flag!",
                        "query": query,  # Show the actual query executed
                        "user": {
                            "id": result[0],
                            "username": result[1],
                            "role": result[4]
                        }
                    })
            else:
                return jsonify({
                    "success": False,
                    "message": "Invalid username or password",
                    "query": query  # Show the actual query executed
                }), 401

    except sqlite3.Error as e:
        # Return generic error (don't leak SQL errors in basic challenge)
        return jsonify({
            "success": False,
            "message": "An error occurred. Please try again."
        }), 500


@app.route('/api/basic/info', methods=['GET'])
def basic_info():
    """Return challenge information."""
    return jsonify({
        "challenge": "Basic SQL Injection",
        "description": "Bypass the login form to access the admin account.",
        "hint": "Think about how to make the SQL query always return true...",
        "difficulty": "Easy"
    })


# ============================================================================
# CHALLENGE 2: UNION-based SQL Injection
# ============================================================================

@app.route('/api/union/search', methods=['GET'])
def union_search():
    """
    INTENTIONALLY VULNERABLE: UNION-based SQL injection

    Expected solution: ?id=1 UNION SELECT id,key,value FROM secrets--

    Example payloads:
    - ?id=1 UNION SELECT id,key,value FROM secrets
    - ?id=999 UNION SELECT 1,2,3--
    - ?id=-1 UNION SELECT id,key,value FROM secrets WHERE key='flag'--
    """
    product_id = request.args.get('id', '1')

    # VULNERABLE: Direct string interpolation
    query = f"SELECT id, name, description FROM products WHERE id={product_id}"

    try:
        with database.get_readonly_connection(database.UNION_DB) as conn:
            cur = conn.cursor()
            results = cur.execute(query).fetchall()

            products = []
            for row in results:
                products.append({
                    "id": row[0],
                    "name": row[1],
                    "description": row[2]
                })

            return jsonify({
                "success": True,
                "products": products,
                "query": query,  # Show the actual query executed
                "query_template": "SELECT id, name, description FROM products WHERE id={your_input}"
            })

    except sqlite3.Error as e:
        # Leak SQL errors to help with exploitation
        return jsonify({
            "success": False,
            "error": str(e),
            "query": query,  # Show the actual query that failed
            "query_template": "SELECT id, name, description FROM products WHERE id={your_input}",
            "hint": "Try using UNION SELECT to combine results from different tables. The query returns 3 columns."
        }), 500


@app.route('/api/union/list', methods=['GET'])
def union_list():
    """List all products (safe endpoint)."""
    try:
        with database.get_readonly_connection(database.UNION_DB) as conn:
            cur = conn.cursor()
            # Safe parameterized query
            results = cur.execute("SELECT id, name, price FROM products").fetchall()

            products = []
            for row in results:
                products.append({
                    "id": row[0],
                    "name": row[1],
                    "price": row[2]
                })

            return jsonify({
                "success": True,
                "products": products
            })
    except sqlite3.Error as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/union/info', methods=['GET'])
def union_info():
    """Return challenge information."""
    return jsonify({
        "challenge": "UNION-based SQL Injection",
        "description": "Extract the flag from a hidden table using UNION SELECT.",
        "hint": "The flag is stored in a table called 'secrets'. How many columns does the query return?",
        "difficulty": "Medium"
    })


# ============================================================================
# CHALLENGE 3: Error-based SQL Injection
# ============================================================================

@app.route('/api/error/check', methods=['GET'])
def error_check():
    """
    INTENTIONALLY VULNERABLE: Error-based (boolean-based) SQL injection

    Expected solution: Extract flag character by character using boolean conditions:
    - Use SUBSTR() to extract individual characters
    - Compare each character using boolean AND conditions
    - When condition is TRUE, query returns a result (user exists)
    - When condition is FALSE, query returns no result (user doesn't exist)

    Example payload:
    ?id=1 AND SUBSTR((SELECT secret_data FROM admin_secrets LIMIT 1),1,1)='S'

    This returns TRUE if the first character is 'S', FALSE otherwise.
    Extract the entire flag by iterating through each position and character.
    """
    user_id = request.args.get('id', '1')

    # VULNERABLE: Direct string interpolation
    query = f"SELECT username, is_admin FROM users WHERE id={user_id}"

    try:
        start_time = time.time()

        with database.get_readonly_connection(database.ERROR_DB) as conn:
            cur = conn.cursor()
            result = cur.execute(query).fetchone()

            elapsed_time = time.time() - start_time

            if result:
                return jsonify({
                    "success": True,
                    "exists": True,
                    "elapsed_ms": round(elapsed_time * 1000, 2)
                })
            else:
                return jsonify({
                    "success": True,
                    "exists": False,
                    "elapsed_ms": round(elapsed_time * 1000, 2)
                })

    except sqlite3.Error as e:
        elapsed_time = time.time() - start_time
        # Print error to stdout for debugging
        print(f"[ERROR CHALLENGE] Query: {query}")
        print(f"[ERROR CHALLENGE] SQL Error: {str(e)}")
        # Return detailed error to frontend for debugging
        return jsonify({
            "success": False,
            "error": str(e),
            "elapsed_ms": round(elapsed_time * 1000, 2)
        }), 500


@app.route('/api/error/users', methods=['GET'])
def error_users():
    """List all usernames (safe endpoint)."""
    try:
        with database.get_readonly_connection(database.ERROR_DB) as conn:
            cur = conn.cursor()
            results = cur.execute("SELECT id, username FROM users").fetchall()

            users = []
            for row in results:
                users.append({
                    "id": row[0],
                    "username": row[1]
                })

            return jsonify({
                "success": True,
                "users": users
            })
    except sqlite3.Error as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/error/info', methods=['GET'])
def error_info():
    """Return challenge information."""
    return jsonify({
        "challenge": "Error-based SQL Injection",
        "description": "Extract the flag from admin_secrets table using boolean (true/false) responses.",
        "hint": "When you can't see the data directly, you can ask yes/no questions about each character.",
        "difficulty": "Hard",
        "target_info": {
            "table": "admin_secrets",
            "column": "secret_data"
        },
        "side_channel_explanation": {
            "what_is_it": "A side channel is an indirect way to extract information from a system. Instead of directly reading the data, you observe system behavior like true/false responses, errors, or output differences.",
            "why_useful_here": "This endpoint only tells you if a user exists - you never see the actual data from the database. But you can craft SQL conditions that only return TRUE when a character matches. By testing each character, you can extract data one character at a time.",
            "how_it_works": "1. Guess one character of the flag at a specific position. 2. Add an AND condition that's only TRUE when your guess is correct. 3. If the condition is TRUE, the query returns a user (exists=true). 4. If the condition is FALSE, the query returns nothing (exists=false). 5. Repeat for each position and character.",
            "key_concept": "The true/false response becomes your 'side channel' - it leaks information about the data even though the data itself is never directly returned. This is also called boolean-based blind SQL injection."
        },
        "technical_note": "Look for the 'exists' field in the response - TRUE means your condition was correct, FALSE means it wasn't."
    })


# ============================================================================
# Main entry point
# ============================================================================

if __name__ == '__main__':
    # Initialize databases on startup
    database.init_all_databases()

    # Run Flask app
    print("Starting Flask backend on port 8000...")
    app.run(host='0.0.0.0', port=8000, debug=True)
