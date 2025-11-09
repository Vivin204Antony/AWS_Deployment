from flask import Flask, render_template, request

application = Flask(__name__)

@application.route('/')
def home():
    return render_template('register.html')

@application.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    password = request.form['password']  # you can store it securely later

    # render success page and pass user details
    return render_template('success.html', name=name, email=email)

if __name__ == '__main__':
    application.run(debug=True)

