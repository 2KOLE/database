from flask import Flask, render_template, request, redirect
from flask_mail import Mail, Message
import os

app = Flask(__name__)

# Email configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = os.environ.get('EMAIL_USER')
app.config['MAIL_PASSWORD'] = os.environ.get('EMAIL_PASS')
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True

mail = Mail(app)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        data = request.form
        msg = Message(
            subject=f"New Service Provider: {data.get('name')}",
            sender=os.environ.get('EMAIL_USER'),
            recipients=[os.environ.get('EMAIL_USER')]
        )
        msg.body = "\n".join([f"{key}: {value}" for key, value in data.items()])
        mail.send(msg)
        return redirect("/")  # Redirect to avoid resubmission
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
