from flask import Flask, render_template
import requests
app = Flask(__name__)

@app.route('/guess/<name>')
def home(name):
    params = {
        'name': name
    }
    gender_response = requests.get("https://api.genderize.io", params=params)
    gender = gender_response.json()['gender']
    age_response = requests.get("https://api.agify.io", params=params)
    age = age_response.json()['age']
    return render_template('index.html', name=name, gender=gender, age=age)

if __name__ == '__main__':
    app.run(debug=True)