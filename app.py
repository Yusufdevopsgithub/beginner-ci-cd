from flask import Flask

app = Flask(__CICD__)

@app.route("/")
def home():
    return "Hello, CI/CD World!"

if __CICD__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

