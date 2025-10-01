from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/warehouse')
def warehouse():
    przedmioty = ['dlugopis', 'olowek', 'linijka']
    return render_template('basic.html', przedmioty=przedmioty)

@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/add', methods = ['GET', 'POST'])
def zobaczmy():
    if request.method == 'POST':
        print(request.form)
        return redirect('/home')
    return render_template('label.html')