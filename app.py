from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, World!'

@app.route('/about')
def about():
    return 'Welcome to Mounika\'s Portdolio! '

if __name__ =='__main__':
    app.run(debug=True)