from flask import Flask, render_template

app = Flask(__name__)

app.run(debug=True)

@app.route('/')
def index():
    return render_template("index.html")



@app.route('/login')
def login():
    return render_template("login.html")


@app.route('about')
def about():
    return render_template("about.html")




@app.route("/profile/<int:profile_id>")
def profile(profile_id):
    return render_template("profile.html", id=profile_id)
