from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

def calculate_age(dob):
    today = datetime.today()
    birth_date = datetime.strptime(dob, "%Y-%m-%d")
    
    age = today.year - birth_date.year
    
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
        
    return age

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    name = request.form['name']
    dob = request.form['dob']
    email = request.form['email']
    
    age = calculate_age(dob)
    
    return render_template('result.html', name=name, age=age, email=email)

if __name__ == '__main__':
    app.run(debug=True)