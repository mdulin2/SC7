from flask import Flask, request
from redis import Redis
#from numpy.random import randint
from flask_cors import CORS, cross_origin
from random import * 
import time
import os

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*", "supports_credentials": True}})

@app.route('/is_checkbox')
@cross_origin()
def chal2():
    # Get parameters from the request
    name = request.args.get('name', '')
    checked = request.args.get('checked', 'false')
    
    # Convert checked string to boolean
    is_checked = checked.lower() == 'true'
    
    # Handle the request based on parameters
    if not name:
        return "Please provide a name"
    
    if is_checked:
        try:
            # Read and return the contents of flag.txt
            with open('flag.txt', 'r') as flag_file:
                flag_content = flag_file.read()
                return f"Congratulations {name}! You successfully enabled the checkbox. Here's your flag: {flag_content}"
        except FileNotFoundError:
            return f"Congratulations {name}! You successfully enabled the checkbox, but the flag file is missing."
        except Exception as e:
            return f"Congratulations {name}! You successfully enabled the checkbox, but there was an error reading the flag: {str(e)}"
    else:
        return f"Hello {name}, but the checkbox is still not enabled. Try again!"

@app.route('/get_ad_flag')
@cross_origin()
def chal3():
    with open('flag2.txt', 'r') as flag_file:
        flag_content = flag_file.read()
        return f"{flag_content}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
