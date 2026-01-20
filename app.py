
from flask import Flask, render_template, redirect, request, url_for, session
import random
from database.tables import create_tables
from database.utility import addUser
from database.utility import checkUserStatus,getPasswordFromDB
from emailsend import emailSend

from itsdangerous import URLSafeTimedSerializer,BadSignature,SignatureExpired



app = Flask(__name__)
app.secret_key = "srinubabu@123"

serializer = URLSafeTimedSerializer(app.secret_key)



# Dummy users store
users = {
    '123': '123',
    '124': '124'
}

@app.route('/')
def home():
    return render_template('home.html')



# ---------------- LOGIN ----------------
@app.route("/login", methods=['GET', 'POST'])
def login():


    msg = request.args.get('msg')


    if request.method == 'POST':
        username = request.form['email']
        password = request.form['password']

        if checkUserStatus(username=username):
            if getPasswordFromDB(username)==password:
                session['username'] = username

                return redirect(url_for('dashboard'))
            else:
                return redirect(url_for('login', msg="Invalid credentials"))
        else:
            return redirect(url_for('login', msg="Invalid credentials"))
        
    return render_template('login.html', msg=msg)


    

# ---------------- OTP ----------------
def otp_generate(email):
    otp = random.randint(1000, 9999)
    token = serializer.dumps(
        {"email":email, "otp":otp},
        salt ="register_otp"
    )
    return otp, token


# ---------------- REGISTER ----------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        session['reg_username'] = request.form['username']
        session['reg_password'] = request.form['password']
        session['reg_email'] = request.form['email']

        otp, token = generate_otp_token(session['reg_email'])
        session['register_otp_token'] = token

        print("Register OTP token:", token)

        session['otp'] = otp_generate()
        # print("---------------OTP is:", session['otp'])
        body="""
                Dear Customer {session['reg_username']},
            """
        emailSend(
            to_email=session['reg_email'],
            header="Notes Management OTP verification",
            body=body
        )

        return redirect(url_for('verifyOtp'))

    return render_template('register.html')

# ---------------- VERIFY OTP ----------------
@app.route("/register/verifyOTP", methods=['GET', 'POST'])
def verifyOtp():
    if 'otp' not in session:
        return redirect(url_for('register'))

    if request.method == 'POST':
        entered_otp = request.form['otp']

        if str(session['otp']) == entered_otp:
            # save user
            # users[session['reg_username']] = session['reg_password']
            add_user=addUser(username=session['reg_username'],
                             email=session['reg_email'],
                             password=session['reg_password'])

            # clear session
            session.pop('otp')
            session.pop('reg_username')
            session.pop('reg_password')
            session.pop('reg_email')

            return redirect(url_for('login', msg="Registration successful"))

        return render_template('verifyOTP.html', msg="Invalid OTP")

    return render_template('verifyOTP.html')

# ---------------- DASHBOARD ----------------
@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))

    return f"Welcome {session['username']} to Dashboard"

# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

# if __name__ == '__main__':
#     create_tables()
#     app.run(debug=True)

if __name__ == "__main__":
    create_tables()
    app.run(debug=True, use_reloader=False)
















