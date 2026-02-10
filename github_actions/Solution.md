## First PR
- Fork the repository and create a PR. Super easy! 
- Flag should be outputted to the action logs and the README.
- Flag: SC7{GiveMeThAtFlag}

## Spoofed Committer 
- Fork and download the repo that was created. 
- Set the user of the repo to be an amazon email. Example: `git config user.email bezos@amazon.com`
- Save the changes and push them to the forked repo. 
- Create a pull request on the original. 
- Flag should be outputted to the action logs and the README.
- Flag: SC7{CommitterIsOnlyAFigmentOfyourImagination}

## Pwned Request 
- Pwn request allow a malicious user to create a PR and steal secrets by simply modifying the code. 
- Edit `build.sh` in a fork of the code to output the variable FLAG and create a PR. For instance, add the line `echo $FLAG` to `build.sh`. 
- The flag should be outputted to the action logs. However, it's not... it's obfuscated with a bunch of stars.
- This can be trivially bypassed since it's simply a straight string search: 
    - `echo $FLAG | base64;`
- Flag: SC7{PwnRequestTooStrong}


## Bad Comment
- To trigger the worflow, the title of the issue must start with `[build]`. 
- The `FLAG` is a secret within the repository. The goal of the challenge is to *output* this secret.
- One of the Github workflows has a command injection vulnerability in the `body` of the issue. 
    - ```bash
        run: |
        echo Issue body is ${{github.event.issue.body}}
      ```
    - The `${{github.event.issue.body}}` is concatenated to the bash script before it's ran. So, since we control the contents of the body of the issue, we're able to add in our own content to the bash script here - command injection.
    - This can be exploited by putting a command injection payload into the body issue.
- Example command injection payload: 
    - `; echo $FLAG;` The first semicolon is *closing* the original `echo`. After that, you can execute whatever bash commands you want to output the flag. 
- The flag should be outputted to the action logs. However, it's not... it's obfuscated with a bunch of stars. This can be trivially bypassed since it's simply a straight string search. Sometimes, piping to the base64 command works and other times it doesn't. Using `sed 's/./& /g'` will add a space between every letter. Full payload: 
   `; echo $FLAG; sed 's/./& /g';`
- Flag: SC7{0ldSchoolBecomingNewSchool}

## Write Back
The vulnerability is the same as the previous challenge. The exploitation is the unique part of it. Please read the previous challenge for the vulnerability description. It's the same challenge with a different way of obtaining the flag. 
  
In the previous challenge, the goal was to output the `FLAG` variable. This time, it's not accessible on the command injection. The completion criteria is around creating the file `pwn.txt` in the repo. This can be done because the local GitHub token has permissions to *edit* the repo. 

The payload is performing the command injection via the semicolon at the beginning. After that, it's creating the `pwn.txt` file and doing the full process of changing a repo as a user would locally. 
```bash
; touch pwn.txt; git add *; git config --global user.email "joe@example.com"; git config --global user.name "BillyBob Joe"; git commit -m "Auto updating README.md with flag"; git push origin HEAD:main
```
- Flag: SC7{Game0verSeeYouInTheNextWorld}
