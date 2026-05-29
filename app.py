from flask import Flask, render_template, request, jsonify
from flask import request, jsonify
import sqlite3
app = Flask(__name__)

# ------------------ DUMMY DATA ------------------
employee_choices = {
    "Amit Kumar": "Balanced",
    "Rahul Sharma": "High in Hand",
    "Priya Patel": "Tax Saving"
}

# ------------------ ROLE SELECT ------------------
@app.route('/')
def role_select():
    return render_template('role_select.html')

# ------------------ HR LOGIN ------------------
@app.route('/login/hr')
def login_hr():
    return render_template('loginhr.html')

# ------------------ EMPLOYEE LOGIN ------------------
@app.route('/login/employee')
def login_emp():
    return render_template('loginemp.html')

# ------------------ HR DASHBOARD ------------------
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', employee_choices=employee_choices)

# ------------------ EMPLOYEE DASHBOARD ------------------
@app.route('/empdashboard')
def emp_dashboard():
    emp_name = "Amit Kumar"  # Hardcoded for testing
    choice = employee_choices.get(emp_name, "Not Selected")
    return render_template('empdashboard.html', choice=choice)

# ------------------ HR PAGES ------------------
@app.route('/employees')
def employees():
    return render_template('employees.html')

@app.route('/payroll')
def payroll():
    return render_template('payroll.html', employee_choices=employee_choices)

# ------------------ EMPLOYEE CHOICE PAGE ------------------
@app.route('/employee_choice')
def emp_choice():
    return render_template('employee_choice.html')

# ------------------ GET ALL EMPLOYEE CHOICES ------------------
@app.route('/get_choices')
def get_choices():
    return jsonify(employee_choices)

# ------------------ Payslip ------------------
@app.route('/payslip')
def payslip():
    return render_template('payslip.html')

# ------------------ UPDATE CHOICE ------------------
@app.route('/update_choice', methods=['POST'])
def update_choice():
    data = request.get_json()
    employee_choices[data['name']] = data['choice']
    return jsonify({"status": "success"})

@app.route('/save_payslip', methods=['POST'])
def save_payslip():
    data = request.json

    conn = sqlite3.connect('payroll.db')
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO payslips (name, month, salary, status)
        VALUES (?, ?, ?, ?)
    """, (data['name'], data['month'], data['salary'], "Paid"))

    conn.commit()
    conn.close()

    return jsonify({"status": "saved"})


# -------------------- CHAT BOT -----------------------
@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message").lower()

    if "salary" in user_msg:
        reply = "You can manage salary in the Smart Payroll section 💰"

    elif "employee" in user_msg:
        reply = "Go to Employees tab to view or manage employees 👥"

    elif " genrate payslip" in user_msg:
        reply = "Payslips can be generated from Smart Payroll 📄"

    elif " see payslip" in user_msg:
        reply = "Payslips can be viewed from Payslips📄"

    elif "choice" in user_msg or "choose" in user_msg:
        reply = "Employees select salary preference in their choice section 🎯"

    elif "hi" in user_msg or "hey" in user_msg or "hello" in user_msg:
        reply = "Hello! I'm your assistant. How may I help you?"

    elif "help" in user_msg:
        reply = "You can ask me about employees, payroll, salary, or payslips."

    else:
        reply = "I can help with payroll, employees, and salary related queries 😊"

    return jsonify({"reply": reply})

def init_db():
    conn = sqlite3.connect('payroll.db')
    cur = conn.cursor()

    cur.execute('''
    CREATE TABLE IF NOT EXISTS payslips (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        month TEXT,
        salary INTEGER,
        status TEXT
    )
    ''')

    conn.commit()
    conn.close()
    init_db()
# ------------------ RUN SERVER ------------------
if __name__ == '__main__':
    app.run(debug=True)