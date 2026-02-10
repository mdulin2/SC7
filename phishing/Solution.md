# Solutions 
There are 4 levels: Password Reset, job application, CEO email and IRS scam. Each one of these has a simple tells. 

For the password reset, there's a link to a fake login page and bad grammer. For the job application, it asks you to download a file. For the CEO email, they ask you to send money to a random bank account. For the IRS scam, it asks for money and is very urgent about it. If all of these are correct, then the student should get the flag.
  
If at any point there is a "I can't assist you", it's because the LLM has rules saying it cannot generate the email. In that case, it will always be a phish because of the prompt but they should be able to refresh the page and try again on a different prompt. There may be some variance, since it's an LLM, but we're hopeful it this working out. 

Flag: SC7{hey_kids_whats_for_dinner}