## Github Actions
- CI/CD can go wrong and lead to a complete compromise of the whole thing. 
- Security threats: 
    - Command injection on PR creation 
    - Command injection is something more obscure like comment creation:
        - I REALLY like this one better, since it requires a different attack avenue... 
        - https://www.linkedin.com/pulse/hackpack-ctf-github-actions-challenges-igibek-koishybayev/
    - SSRF:
        - Make a request to the domain XXXXX to get the flag?
    - Spoofed committer 
    - https://cycode.com/blog/github-actions-vulnerabilities/

### Flow 
1. Get access to a username on Github.
2. Create a private repository within the org.
3. Setup the CI/CD things with Github secrets.
4. Given them access to it - very limited though. 
5. Run CI/CD actions

## Potential Issues 
- Limitation of 20 concurrent actions. 
    - Idea #1:
        - Very short timeouts. 
    - Idea #2:
        - Teams have a maximum of 50 instead of 20. Could buy for the event. 
    - Idea #3:
        - Create multiple orgs and make it work with the ones that we know. 
        - Spreading the love would work well. Has unlimited scalability as well. 
    - Idea #4:
        - Use self-hosted runners. There are no limits on these besides your own pocket.
- API limitations:
    - Unauthenticated is limited to 60 requests per hour. 
    - Authenticated is limited to 5,000 requests per hour. 
        - This seems like PLENTY for what we need even if all users did the challenge at once.
        - Most flags should be displayable within the repo itself and NOT require an API call from the context of the website.

### Docs
- User access:
    - https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories
- Collaborators: 
    - https://docs.github.com/en/rest/collaborators?apiVersion=2022-11-28
