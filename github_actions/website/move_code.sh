#!/bin/bash 

###
# Code is also assumed to have been copied into the folder being executed in already.
####

# Move to the directory of the copied code
cd $1

git init 
git remote add origin https://github.com/$2/$3

git config --global user.name "Spokane CyberCup" 
git config --global user.email "ci@spokanectf.github.io"
git config --global init.defaultBranch main 

git add . 
git commit -m "Creating template repo" 
git push https://$4:$5@github.com/$2/$3 --force # Black magic usage of creds 
