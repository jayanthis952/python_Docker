from flask import Flask
import socket

app = Flask(__name__)

@app.route('/')
def say_hello():
    return 'Hello, this is from Docker Container'

@app.route('/name')
def return_name():
    return 'My name is Jayanthi'

@app.route('/hostname')
def return_hostname():
    hostname = socket.gethostname()
    return f'Hostname: {hostname}'

@app.route('/ip')
def return_ip():
    hostname = socket.gethostname()
    ip_address = socket.gethostbyname(hostname)
    return f'IP Address: {ip_address}'

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8080)
