from flask import Flask, render_template, request, redirect, url_for, session
from model import analyze_risk

app = Flask(__name__)
app.secret_key = "mental_health_secret"

# Store high-risk students with suggestions
high_risk_students = []

# ---------------- LOGIN ----------------
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        role = request.form['role']
        username = request.form['username']

        session['role'] = role
        session['user'] = username

        if role == "student":
            return redirect(url_for('assessment'))
        else:
            return redirect(url_for('counselor'))

    return render_template('login.html')

# ---------------- ASSESSMENT ----------------
@app.route('/assessment', methods=['GET', 'POST'])
def assessment():
    if request.method == 'POST':
        sleep = int(request.form['sleep'])
        workload = int(request.form['workload'])
        screen = int(request.form['screen'])
        mood = int(request.form['mood'])
        attendance = int(request.form['attendance'])

        risk = analyze_risk(sleep, workload, screen, mood, attendance)
        session['risk'] = risk

        # Add high-risk student only once
        if risk == "High":
            exists = any(s['name'] == session['user'] for s in high_risk_students)
            if not exists:
                high_risk_students.append({
                    "name": session['user'],
                    "risk": risk,
                    "suggestion": ""
                })
            return redirect(url_for('counselor'))

        return redirect(url_for('result'))

    return render_template('assessment.html')

# ---------------- RESULT ----------------
@app.route('/result')
def result():
    return render_template('result.html', risk=session.get('risk'))

# ---------------- TRENDS ----------------
@app.route('/trends')
def trends():
    return render_template('trends.html', risk=session.get('risk'))

# ---------------- COUNSELOR DASHBOARD ----------------
@app.route('/counselor', methods=['GET', 'POST'])
def counselor():
    message = ""

    if request.method == 'POST':
        student_name = request.form['student']
        suggestion = request.form['suggestion']

        for s in high_risk_students:
            if s['name'] == student_name:
                s['suggestion'] = suggestion
                message = f"Suggestion sent to {student_name}"
                break

    return render_template(
        'counselor.html',
        students=high_risk_students,
        message=message
    )

# ---------------- STUDENT VIEW SUGGESTION ----------------
@app.route('/student')
def student():
    username = session.get('user')

    suggestion = "No suggestion yet"
    for s in high_risk_students:
        if s['name'] == username:
            suggestion = s.get('suggestion', suggestion)

    return render_template(
        'student.html',
        suggestion=suggestion
    )

# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)