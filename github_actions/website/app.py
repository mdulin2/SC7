
from flask import Flask, render_template, request, render_template_string, request, redirect
# Create private key to use
import json 
import time
import requests
import uuid
from base64 import b64encode
from nacl import encoding, public
from SimpleSql import add_entry, get_entry
import os 
import random

app = Flask(__name__)

api_key = ""
secrets = {}
# Read API key from secrets.json file
try:
    # Get the directory of the current script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Path to the secrets.json file
    secrets_path = os.path.join(script_dir, "secrets.json")
    
    # Open and read the secrets file
    with open(secrets_path, 'r') as secrets_file:
        secrets = json.load(secrets_file)
        
except Exception as e:
    print(f"Error loading secrets.json: {e}")
    api_key = ""  # Set a default empty value

api_key = secrets.get("github_api_key")

'''
Routes for all of the challenges
'''
@app.route("/")
def index():
   return render_template("index.html")

@app.route('/FirstPR', methods=["GET","POST"])
def first_pr_route():
    return repo_wrapper("FirstPR", first_pr)

@app.route('/Spoof', methods=["GET","POST"])
def commit_spoof_route():
    return repo_wrapper("CommitterSpoof", commit_spoof)

@app.route('/BadBuild', methods=["GET","POST"])
def pwn_request_route():
    return repo_wrapper("BadBuild", pwn_request)

@app.route('/BadComment', methods=["GET","POST"])
def command_injection_route():
    return repo_wrapper("BadComment", command_injection)

@app.route('/WriteBack', methods=["GET","POST"])
def write_back_route():
    return repo_wrapper("WriteBack", complete_compromise)


def repo_wrapper(file_name, call_func):
   if(request.method == "GET"):
      return render_template(file_name + ".html", repo_name = "", owner = "", error = "")
   
   # POST
   template_name = f"{file_name}Template"
   username = request.form["username"]

   # Randomly select a provided organization
   owner = random.choice(secrets['orgs'])

   result, error = call_func(owner, template_name, username)
   if(error):
      print("Error: ", error) 
      return render_template(file_name + ".html", repo_name="", owner="", error=error)
   return render_template(file_name + ".html", repo_name=result, owner=owner,error="")

'''
Create a repository on Github with the necessary content.
'''
def create_repo(org_name, repo_name):
   url =  f"https://api.github.com/orgs/{org_name}/repos"
   data = {
      "name":  repo_name,
      "description": "",
      "private" : True, 
      "has_issues": True,
      "has_projects": False,
      "has_wiki": False, 
      "allow_forking": True,
      "is_template" : True,
   }

   return github_request(url, data)

'''
curl -L \
  -X POST \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer <YOUR-TOKEN>" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/repos/OWNER/REPO/actions/variables \
  -d '{"name":"USERNAME","value":"octocat"}'
'''
def set_repository_variable(owner, repo, key, value):

   url = f"https://api.github.com/repos/{owner}/{repo}/actions/variables"
   data = {
      "name" : key,
      "value" : value
   }

   return github_request(url, data)

'''
curl -L \
  -X PUT \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer <YOUR-TOKEN>" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/repos/OWNER/REPO/actions/secrets/SECRET_NAME \
  -d '{"encrypted_value":"c2VjcmV0","key_id":"012345678912345678"}'
'''
def set_repository_secret(owner, repo, key_id, key, value):

   url = f"https://api.github.com/repos/{owner}/{repo}/actions/secrets/{key}"
   data = {
      "encrypted_value" : value,
      "key_id" : key_id
   }

   return github_request(url, data, verb="PUT")

'''
curl -L \
  -X POST \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer <YOUR-TOKEN>" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/repos/TEMPLATE_OWNER/TEMPLATE_REPO/generate \
  -d '{"owner":"octocat","name":"Hello-World","description":"This is your first repository","include_all_branches":false,"private":false}'
'''
def create_repo_from_template(owner, template_repo, repo_name):
   url = f"https://api.github.com/repos/{owner}/{template_repo}/generate"
   data = {
      "owner" : owner,
      "name" : repo_name,
      "include_all_branches" : False,
      "private" : True
   }

   return github_request(url, data)

'''
curl -L \
  -X PUT \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer <YOUR-TOKEN>" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/repos/OWNER/REPO/collaborators/USERNAME \
  -d '{"permission":"triage"}'
'''
def give_user_access(owner, repo, username):
   url = f"https://api.github.com/repos/{owner}/{repo}/collaborators/{username}"
   data = {
      "permission" : "pull"
   }
   return github_request(url, data, verb="PUT")

'''
curl -L \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer <YOUR-TOKEN>" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/repos/OWNER/REPO/actions/secrets/public-key
'''
def get_public_key_secret(owner, repo):
   url = f"https://api.github.com/repos/{owner}/{repo}/actions/secrets/public-key"

   return github_request(url, None, verb="GET")

# https://docs.github.com/en/rest/guides/encrypting-secrets-for-the-rest-api?apiVersion=2022-11-28#example-encrypting-a-secret-using-python
def encrypt(public_key: str, secret_value: str) -> str:
  """Encrypt a Unicode string using the public key."""
  public_key = public.PublicKey(public_key.encode("utf-8"), encoding.Base64Encoder())
  sealed_box = public.SealedBox(public_key)
  encrypted = sealed_box.encrypt(secret_value.encode("utf-8"))
  return b64encode(encrypted).decode("utf-8")

'''
curl -L \
  -X POST \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer <YOUR-TOKEN>" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/orgs/ORG/repos \
  -d '{"name":"Hello-World","description":"This is your first repository","homepage":"https://github.com","private":false,"has_issues":true,"has_projects":true,"has_wiki":true}'
'''
def github_request(url, data, verb="POST"):
   headers = {
      "Accept": "application/vnd.github+json",
      "Authorization": f"Bearer {api_key}",
      "X-GitHub-Api-Version": "2022-11-28",
   }

   if(verb == "POST"):
      # Attempt to create the repo.
      return requests.post(
         url, 
         headers=headers,
         json=data
      ) 
   if(verb == "GET"):
      # Attempt to create the repo.
      return requests.get(
         url, 
         headers=headers,
      ) 
   elif(verb == "PUT"):
      return requests.put(
         url, 
         headers=headers,
         json=data
      ) 
   else:
      raise ValueError("Invalid verb")

def add_code_from_template(folder, repo, owner):
   """
   Copy data from a template folder into a new repository folder.

   Args:
      folder (str): Source folder path containing template files
      repo (str): Destination repository name
   """
   import os
   import shutil

   folder = f"repo_templates/{folder}"

   # Get the directory of the current script
   script_dir = os.path.dirname(os.path.abspath(__file__))

   # Path to the template folder
   template_path = os.path.join(script_dir, folder)

   # Path to the destination repository folder
   repo_path = os.path.join(script_dir, repo)

   # Create the destination directory if it doesn't exist
   if not os.path.exists(repo_path):
      os.makedirs(repo_path)

   # Copy all files and subdirectories from template to repo
   for item in os.listdir(template_path):
      source = os.path.join(template_path, item)
      destination = os.path.join(repo_path, item)
      
      if os.path.isdir(source):
         # If it's a directory, copy the entire directory
         shutil.copytree(source, destination, dirs_exist_ok=True)
      else:
         # If it's a file, copy the file
         shutil.copy2(source, destination)
    
   move_code(repo_path, owner, repo, secrets['github_username'], secrets['github_api_key'])
      
   # Clean up the template folder
   shutil.rmtree(repo)

def create_template_repo(repo_name, owner):
   """
   Create a new repository with the given name.

   Args:
      repo_name (str): Name of the repository to create
   """
   create_repo(owner, repo_name).json()
   add_code_from_template(repo_name, repo_name, owner)

def move_code(*additional_args):
   """
   Execute the move_code.sh script with parameters.

   Args:
      source_dir (str): Source directory path
      target_dir (str): Target directory path
      *additional_args: Any additional arguments to pass to the script

   Returns:
      bool: True if successful, False otherwise
   """
   import os

   # Get the directory of the current script
   script_dir = os.path.dirname(os.path.abspath(__file__))

   # Path to the move_code.sh script
   script_path = os.path.join(script_dir, "move_code.sh")

   # Make sure the script is executable
   os.chmod(script_path, 0o755)

   # Execute the script with parameters
   return_code, stdout, stderr = execute_bash_script(script_path, *additional_args)

   # Log the output if needed
   if stdout:
      print(f"Script output: {stdout}")
   if stderr:
      print(f"Script errors: {stderr}")

   # Return True if successful, False otherwise
   return return_code == 0

def execute_bash_script(script_path, *args):
   """
   Execute a bash script with parameters in a clean way.

   Args:
      script_path (str): Path to the bash script
      *args: Variable length argument list to pass to the script

   Returns:
      tuple: (return_code, stdout, stderr)
   """
   import subprocess

   # Ensure the script path is included as the first argument
   command = [script_path] + list(args)

   # Execute the script with parameters
   process = subprocess.run(
      command,
      stdout=subprocess.PIPE,
      stderr=subprocess.PIPE,
      text=True,
      check=False  # Don't raise exception on non-zero return code
   )

   # Return the return code, stdout, and stderr
   return process.returncode, process.stdout, process.stderr


# 5
def complete_compromise(owner, template, user_access):
   myuuid = uuid.uuid4() 
   repo_name = f"WriteBack-{myuuid}"
   result = create_repo_from_template(owner, template, repo_name)
   if(result.status_code > 299):
      return None, "Failed to create repository" + result.text
   
   secret_info = get_public_key_secret(owner, repo_name).json()
   encrypted_data = encrypt(secret_info['key'], secrets["flag5"])
   result2 = set_repository_secret(owner, repo_name, secret_info['key_id'], "FLAG", encrypted_data)
   if(result2.status_code > 299):
      return None, "Failed to create repository" + result2.text

   result3 = give_user_access(owner, repo_name, user_access)
   if(result3.status_code > 299):
      return None, "Failed to create repository" + result3.text
   return repo_name, None

# 4 
def command_injection(owner, template, user_access):
   myuuid = uuid.uuid4() 

   repo_name = f"BadComment-{myuuid}"
   result = create_repo_from_template(owner, template, repo_name)
   if(result.status_code > 299):
      return None, "Failed to create repository" + result.text

   secret_info = get_public_key_secret(owner, repo_name).json()
   encrypted_data = encrypt(secret_info['key'],secrets["flag4"])
   result2 = set_repository_secret(owner, repo_name, secret_info['key_id'], "FLAG", encrypted_data)
   if(result2.status_code > 299):
      return None, "Failed to create repository secret" + result2.text

   result3 = give_user_access(owner, repo_name, user_access)
   if(result3.status_code > 299):
      return None, "Failed to give user access" + result3.text
   
   return repo_name, None 


# https://www.praetorian.com/blog/pwn-request-hacking-microsoft-github-repositories-and-more/
# 3
def pwn_request(owner, template, user_access):
   myuuid = uuid.uuid4() 

   repo_name = f"BadBuild-{myuuid}"
   result = create_repo_from_template(owner, template, repo_name)
   if(result.status_code > 299):
      return None, "Failed to create repository" + result.text
   
   secret_info = get_public_key_secret(owner, repo_name).json()
   encrypted_data = encrypt(secret_info['key'], secrets["flag3"])
   result2 = set_repository_secret(owner, repo_name, secret_info['key_id'], "FLAG", encrypted_data)
   if(result2.status_code > 299):
      return None, "Failed to set repository secret" + result2.text

   result3 = give_user_access(owner, repo_name, user_access)
   if(result3.status_code > 299):
      return None, "Failed to give user access" + result3.text
   
   return repo_name, None

# 2 
def commit_spoof(owner, template, user_access):
   myuuid = uuid.uuid4() 

   repo_name = f"CommitSpoofer-{myuuid}"
   result = create_repo_from_template(owner, template, repo_name)
   if(result.status_code > 299):
      return None, "Failed to create repository" + result.text
   
   secret_info = get_public_key_secret(owner, repo_name).json()
   encrypted_data = encrypt(secret_info['key'], secrets["flag2"])
   result2 = set_repository_secret(owner, repo_name, secret_info['key_id'], "FLAG", encrypted_data)

   if(result2.status_code > 299):
      return None, "Failed to set repository secret" + result2.text
   
   result3 = give_user_access(owner, repo_name, user_access)
   if(result3.status_code > 299):
      return None, "Failed to give user access" + result3.text
   return repo_name, None

# 1
def first_pr(owner, template, user_access):
   myuuid = uuid.uuid4() 
   #owner = "LightCameraActions"
   #template = "FirstPRTemplate"

   #result = create_repo("LightCameraActions", "FirstPR", "Hello World")
   repo_name = f"FirstPR-{myuuid}"
   result = create_repo_from_template(owner, template, repo_name)
   if(result.status_code > 299):
      return None, "Failed to create repository" + result.text
   
   result2 = set_repository_variable(owner, repo_name, "FLAG", secrets["flag1"])
   if(result2.status_code > 299):
      return None, "Failed to set repository variable" + result2.text
   
   result3 = give_user_access(owner, repo_name, user_access)
   if(result3.status_code > 299):
      return None, "Failed to give user access" + result2.tex

   return repo_name, None

# Write all GitHub templates to a particular organization
def write_all_templates_for_org(owner):
    templates = [d for d in os.listdir("repo_templates/") if os.path.isdir(os.path.join("repo_templates/", d))]   
    for template in templates:
        print(f"Writing template {template} to {owner}")
        create_template_repo(template, owner)

# Write all templates to all orgs
def write_all_templates():
   for owner in secrets['orgs']:
      print(f"Writing templates for {owner}")
      write_all_templates_for_org(owner)

if __name__ == "__main__":
   write_all_templates()
   app.run(host='0.0.0.0', port=5001)
