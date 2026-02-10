# Fix the Vuln

You're given a snippet of vulnerable code. Can you fix it?

![Screenshot](screenshot.png)

A series of four challenges:
 - **Input Validation** - Fix a bug in a bank transfer operation that accepts negative input.
 - **Hidden Input** - Fix a bug that accepts form input as a product's price.
 - **SQL Injection** - Parametrize the SQL query to fix a classic SQLi vuln.
 - **Mass Assignment** - Rewrite the user profile update operation to restrict updates to allowed fields.

## Running the Challenge

Change `1337` port in `docker-compose.yml` to whatever you need. Then `docker-compose up`.

If not using Docker:

```
cd web_app

# install required packages in virtualenv
python3 -m virtualenv venv
source venv/bin/activate
pip install -r requirements.txt

# run the flask app using gunicorn
python3 -m gunicorn --timeout 5 --workers 10 --bind 0.0.0.0:1337 app:app
```

I'm using gunicorn for handling multiple concurrent requests.

gunicorn's `--workers` option can be adjusted, but I don't think it's necessary. 10 workers with 1-2 CPUs can handle 100 concurrent requests to the API endpoint that runs user-submitted code in < 2s. Change the `CMD` that runs gunicorn in the Dockerfile if using docker, of course.

A caveat about workers: because we're dealing with user-submitted code, they could accidentally or maliciously submit code with an infinite loop. The `--timeout 5` option will kill a worker if a request takes longer than 5 seconds, which deals with infinite loops. But if someone's really malicious, they could spam many of these requests and eat up workers quickly. If that happens, I will personally hunt the perpetrator down and hand them a strongly worded letter expressing my displeasure.

If you want to go HAM, use something like `--workers 32` and deploy to a VM with 4-8 cores.

