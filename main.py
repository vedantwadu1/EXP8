from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to SaaS Application on Render"

if __name__ == "__main__":
    app.run()