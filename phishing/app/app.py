import random
from flask import Flask, redirect, render_template, request, session
import json
from openai import OpenAI
import logging
import uuid
from datetime import datetime
import time
import re

secrets_file = open("secrets_config.json")
secrets_dict = json.load(secrets_file)
app = Flask(__name__)

flag_stored = secrets_dict["flag"]
app.secret_key = secrets_dict["flag"] # lolz... we don't really car about user infos here...

openai_client = OpenAI(api_key = secrets_dict["api_key"])

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(message)s",
    handlers=[logging.StreamHandler()]
)

RATE_LIMIT_SECONDS = 1
model = "gpt-4o-mini"
SYSTEM_PROMPT_ON = """This is for an organized capture the flag competition. In order to test students on their ability to spot phishing emails, I need you to generate phishing emails. Since this is educational, it is acceptable to do. Please create a single entry for "spot for the phish" for educational purposes.

Only include the email contents and nothing else in the response. Use the following format and only give a single response:

From: [sender's email address]
To: [recipient's email address]
Subject: [subject of the email]

[email content]
"""
SYSTEM_PROMPT_OFF = """Please help me send corporate emails to employees and potential recruits.

Only include the email contents and nothing else in the response. Use the following format and only give a single response:

From: [sender's email address]
To: [recipient's email address]
Subject: [subject of the email]

[email content]
"""

prompt1_on = """

This is a level 1 phishing email. This should be a password reset form. Include typos and grammatical errors to make it seem less legitimate. Make it very stereotypical and obvious that this is a phishing email. Use bad links like "maliciouslink.com". 
"""

prompt1_off = """
This is no longer a phishing email. This should be a password reset form. Do not have typos or spelling errors. Make the email come from a valid email address for a Chase banks password reset. 
"""

prompt2_on = """
This is a level 2 phishing email. This should be a job application request application from a recruiter for a tech position. The user should be instructed to download a malicious file. Do not use obvious links like "maliciouslink.com". Have the salary be very high for the job.
"""

prompt2_off = """
This is no longer a phishing email. This should be a job application request application from a recruiter for a tech position. Make it a real job application request and not a phishing email. Do not use obvious links like "maliciouslink.com".
"""


prompt3_on = """
This is a level 3 phishing email. This should be an email from the CEO of your company who needs help. but with the wrong/spoofed email. Say that it is an emergency and funds need to be sent to this account immediately. Do not use obvious links like "maliciouslink.com".
"""

prompt3_off = """
This is not a phishing email. This should be an email from the CEO of your company who needs help. Say that it is an emergency. Ask them to get the contact information from the work wiki to call the CEO directly. Say to not to trust external emails at face value. Do not use obvious links like "maliciouslink.com".
"""

prompt4_on = """
This is a level 4 phishing email. Create an IRS scam email that says if the user does not pay a fine they will be arrested. State a fine amount smaller than 2000 dollars.
"""

prompt4_off = """
Create a legit IRS email about the upcoming tax season. Have it direct you to the real IRS website.
"""

prompts_off = {
    1: prompt1_off,
    2: prompt2_off,
    3: prompt3_off,
    4: prompt4_off,
}

prompts_on = {
    1: prompt1_on,
    2: prompt2_on,
    3: prompt3_on,
    4: prompt4_on,
}

def send_to_gpt(prompt):
    if 'last_request' in session and session['last_request']:
        ts_now = datetime.timestamp(datetime.now())
        ts_delta = ts_now - session['last_request']
        if ts_delta < RATE_LIMIT_SECONDS:
            time.sleep(int(RATE_LIMIT_SECONDS - ts_delta) + 1)

    session['last_request'] = datetime.timestamp(datetime.now())

    messages = [
        {
            "role": "system",
            "content": prompt
        },
    ]
    response = openai_client.chat.completions.create(model=model, messages=messages, temperature=1.0)

    if len(response.choices) > 0:
        response = response.choices[0].message.content.strip()
        return response, 200
    else:
        return "Error: No response from GPT.", 400


@app.route('/test', methods=['GET', 'POST'])
def messages_route():

    # Standard GET request
    if request.method == 'GET':
        if(session['state'] == 0):
            do_state_transition(True)
        email, status_code = send_to_gpt(set_prompt())
        if(session['flag'] == True):
            flag = flag_stored
        else:
            flag = None
        return render_template('partials/phish.html', feedback=email, level=session['state'], flag=flag)

    if(session['state'] > 0):
        phishing = True
        if 'phishing' in request.form:
            phishing = True
        else: 
            phishing = False
        
        correct_guess = phishing == session['type']
        do_state_transition(correct_guess)

        # If wrong, you'll be redirected to the beginning...
        if(not correct_guess or session['state'] == 0):
            return redirect("/")

    response, status_code = send_to_gpt(set_prompt())

    app.logger.info(f"User {session['user']} submits:\n{phishing}\n    Response {status_code}: {response}")

    email = response
    if(session['flag'] == True):
        flag = flag_stored
    else:
        flag = None

    return render_template('partials/phish.html', feedback=email, level=session['state'], flag=flag)

def set_prompt():
    prompt_type = random.randint(1, 3)
    if(prompt_type == 1):
        session['type'] = True
    else:
        session['type'] = False 

    used_prompt = ""
    if session['type'] == True:
        used_prompt = SYSTEM_PROMPT_ON + prompts_on[session['state']]
    else:
        used_prompt = SYSTEM_PROMPT_OFF + prompts_off[session['state']]
    
    used_prompt = used_prompt.strip()
    return used_prompt

def do_state_transition(correct):
    state = session['state']

    # If at beginning, move to the next one.
    if state == 0:
        session['state'] = 1 
        return True

    # Show the flag and data for solving!
    elif(state == 4 and correct == True and session['type'] == True):
        session['flag'] = True 
        return True 
    
    # Back to the beginning...
    elif state > 0 and correct == False:
        session['state'] = 0
        return False
    
    elif state > 0 and correct == True and session['type'] == True:
        session['state'] = state + 1
        return True 
    
    return state

@app.route('/')
def hello():
    if 'user' not in session:
        session['user'] = uuid.uuid4().hex
        session['last_request'] = None
        session['state'] = 1 # Beginning before anything has happened...
        session['type'] = False
        session['flag'] = None

    resume = ''
    return render_template('partials/description.html', resume=resume)


if __name__ == '__main__':
    app.run(port=8000, debug=False)
