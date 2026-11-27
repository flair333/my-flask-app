
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to Azure App Service!</h1>
    <p>My first Python application is running in Azure Cloud.</p>
    """

if __name__ == "__main__":
    app.run()
