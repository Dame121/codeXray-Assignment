from flask import Flask, request, jsonify, render_template_string
import security  # your security.py file

app = Flask(__name__)

# --- Simple HTML Frontend (GUI) ---
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>User Auth Test</title>
    <style>
        body { font-family: Arial; background: #f6f7fb; text-align: center; margin-top: 50px; }
        h2 { color: #333; }
        form { background: white; padding: 20px; margin: 10px auto; width: 300px; border-radius: 10px; box-shadow: 0 0 8px rgba(0,0,0,0.1); }
        input { padding: 10px; width: 90%; margin-bottom: 10px; }
        button { padding: 10px; background: #007bff; color: white; border: none; border-radius: 5px; cursor: pointer; }
        button:hover { background: #0056b3; }
        .response { margin-top: 20px; }
    </style>
</head>
<body>
    <h2>Flask User Authentication</h2>

    <form id="registerForm">
        <h3>Register</h3>
        <input type="text" id="regUsername" placeholder="Username" required><br>
        <input type="password" id="regPassword" placeholder="Password" required><br>
        <button type="submit">Register</button>
    </form>

    <form id="loginForm">
        <h3>Login</h3>
        <input type="text" id="loginUsername" placeholder="Username" required><br>
        <input type="password" id="loginPassword" placeholder="Password" required><br>
        <button type="submit">Login</button>
    </form>

    <form id="validateForm">
        <h3>Validate Session</h3>
        <input type="text" id="sessionToken" placeholder="Session Token" required><br>
        <button type="submit">Validate</button>
    </form>

    <div class="response" id="responseBox"></div>

<script>
const responseBox = document.getElementById('responseBox');

document.getElementById('registerForm').onsubmit = async (e) => {
    e.preventDefault();
    const res = await fetch('/register', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            username: document.getElementById('regUsername').value,
            password: document.getElementById('regPassword').value
        })
    });
    const data = await res.json();
    responseBox.innerText = JSON.stringify(data, null, 2);
};

document.getElementById('loginForm').onsubmit = async (e) => {
    e.preventDefault();
    const res = await fetch('/login', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            username: document.getElementById('loginUsername').value,
            password: document.getElementById('loginPassword').value
        })
    });
    const data = await res.json();
    responseBox.innerText = JSON.stringify(data, null, 2);
    if (data.session_token) {
        document.getElementById('sessionToken').value = data.session_token;
    }
};

document.getElementById('validateForm').onsubmit = async (e) => {
    e.preventDefault();
    const res = await fetch('/validate-session', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            session_token: document.getElementById('sessionToken').value
        })
    });
    const data = await res.json();
    responseBox.innerText = JSON.stringify(data, null, 2);
};
</script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_PAGE)

# --- API Routes ---
@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Username and password are required."}), 400

    success, message = security.register_user(username, password)
    if success:
        return jsonify({"message": message}), 201
    else:
        return jsonify({"error": message}), 409

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    session_id, message = security.login_user(username, password)
    if session_id:
        return jsonify({"message": message, "session_token": session_id}), 200
    else:
        return jsonify({"error": message}), 401

@app.route('/validate-session', methods=['POST'])
def validate():
    data = request.get_json()
    token = data.get('session_token')
    if not token:
        return jsonify({"error": "Session token is required."}), 400

    if security.validate_session(token):
        return jsonify({"message": "Session is valid."}), 200
    else:
        return jsonify({"error": "Invalid or expired session."}), 401

if __name__ == '__main__':
    app.run(debug=True, port=5001)
