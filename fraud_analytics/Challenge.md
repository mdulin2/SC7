## Fraud 

In the state of Washington, there has been a major increase in fraud recently. Can you figure out the company and city of where the credit card is being initially stolen from via a skimmer?

The attached csv file has a list of credit purchases from oldest to newest. They are marked with a credit card number, a company, a city location where the purchase took place, an amount and a timestamp. Most importantly, each purchase has a flag for whether is is fraudulent or not in the last field. This data should be sufficient for determining the source of the fraud. 

The flag is the company and city in the following format: `company name,city`. If there are spaces in the company name, just leave them in. You will only get 3 attempts per team at solving this. So, use them wisely. If you think you have the proper combination of company name and city but think the format was just wrong, then bring it up with a coach and they can check for you.

Hints: 
* You will need to analyze data for both fraudulent and non-fraudulent purchases. Analyzing only the fraudulent purchases alone will only get you so far. 
* This *likely* requires programming to solve. 
* There is some *noise* in the data for fraud. However, most of it still stems from the same location.