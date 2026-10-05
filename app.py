import random
import socket
from flask import Flask

app = Flask(__name__)

JOKES=["joke11", "joke21", "joke31", "joke41"]

@app.route("/")
def tell_a_joke(): 
    joke = random.choice(JOKES)
    hostname = socket.gethostname()
    return f"{joke}\n[v2] (Served by: {hostname})\n"

if __name__=="__main__":
    app.run(host='0.0.0.0', port=8080)

