from flask import Flask, render_template

app = Flask(__name__)

# 1. Home Page Route
@app.route('/')
def home():
    return render_template('home.html')

# 2. Contact Page Route
@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    # Debug mode on rakhne se code change karne par server apne aap reload ho jata hai
    app.run(debug=True)