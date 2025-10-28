from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

# MySQL Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="ashok",
    database="pybank"
)
cursor = db.cursor()

balance = 0.0
transactions = []

@app.route('/')
def home():
    return "🏦 Welcome to My Banking App!"

@app.route('/deposit', methods=['GET', 'POST'])
def deposit():
    global balance
    amount = float(request.args.get('amount', 0))
    balance += amount
    transactions.append(f"Deposited {amount}")
    cursor.execute("INSERT INTO transactions (type, amount) VALUES (%s, %s)", ("Deposit", amount))
    db.commit()
    return jsonify({"message": f"Deposited {amount}", "balance": balance})

@app.route('/withdraw', methods=['GET', 'POST'])
def withdraw():
    global balance
    amount = float(request.args.get('amount', 0))
    if amount > balance:
        return jsonify({"error": "Insufficient funds"})
    balance -= amount
    transactions.append(f"Withdrew {amount}")
    cursor.execute("INSERT INTO transactions (type, amount) VALUES (%s, %s)", ("Withdraw", amount))
    db.commit()
    return jsonify({"message": f"Withdrew {amount}", "balance": balance})

@app.route('/balance', methods=['GET'])
def check_balance():
    return jsonify({"balance": balance})

@app.route('/history', methods=['GET'])
def history():
    cursor.execute("SELECT * FROM transactions")
    rows = cursor.fetchall()
    return jsonify({"transactions": rows})

if __name__ == "__main__":
    app.run(debug=True)
