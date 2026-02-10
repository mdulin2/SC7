## First PR 
Simply make a PR on a repository! If you do, you'll get the flag :) 
  
Go to the website and create an individual repo. Once you create the PR, go back to the README.md and the flag will magically appear. 

## Spoofed Committer (Unused at Event) 
Create a PR as jeff@amazon.com. That simple! The email used on the commit is actually NOT verified.
  
Go to the website and create an individual repo. Once you create the PR with the committer as jeff@amazon.com, go back to the README.md and the flag will magically appear. 

Hints: 
* There is a local config setting per repository that can be used instead of a global one.
* The GitHub Actions being ran have console logs. These can be reviewed in the `Actions` tab.

## Bad Build - Pwn Request
Create a PR that leaks the environment secret ``FLAG` from the repo. This can be done via making a particuarly crafted PR that modifies a particular file. This is commonly referred to as a `Pwn Request`. 
  
Go to the website and create an individual repo. 
  
Hints: 
* The GitHub Actions being ran have console logs. These can be reviewed in the `Actions` tab.
* If the `FLAG` is outputted to the console of the Action directly, it will be obfuscated. Try to base64 encode the data or modify it in some way instead.

## Bad Comment
Every time an *issue* is created with `[build]` in the title, it will execute a build of the main repository. There is a vulnerability in the build process that can be exploited. Use this vulnerability to output the `FLAG` secret from the repository.

Go to the website and create an individual repo to test with. 

Hints: 
* The GitHub Actions being ran have console logs. These can be reviewed in the `Actions` tab.
* If the `FLAG` is outputted to the console of the Action directly, it will be obfuscated. Try to base64 encode the data or modify it in some way instead.

## Write back 
Every time an *issue* is created with `[build]` in the title, it will execute a build of the main repository. There is a vulnerability (same as the previous challenge) in the build process that can be exploited. This time, you can't just output the flag; there's a different completion criteria.

You need to create the file `pwn.txt` in the context of the main repository. To do this, abuse the permissions of the workflow's executing user. Once this is done properly, the `FLAG` will be outputted to the README.md file.

Go to the website and create an individual repo to test with. 

Hints: 
* The GitHub Actions being ran have console logs. These can be reviewed in the `Actions` tab. This will be useful for debugging. 
* Use the same vulnerability as the previous challenge. You will need to use a more sophiscated payload though.
* The `GITHUB_TOKEN` gives the entity permissions to write back to the repo. So, don't worry about getting the new permissions - you only need to edit the code.
