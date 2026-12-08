from flask import Flask # imports  Flask so we can use it

app = Flask(__name__) # Creates a flask application

@app.route('/') # Connect the URL / t othe function underneath
def home(): # Python Functin

    return "Hello From Flask" # Returned value becomes the response

if __name__ == '__main__': # Only starts the server when file ran directly

    app.run(debug=True) # Start the flask development server. Debug = True gives  useful development error message
