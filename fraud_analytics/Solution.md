## Fraud 
If a student has the correct answer but can't figure out how to format the flag then just give them the format of the flag. 

The fraudulent purchases only indicate that a fraud has occurred on the card. This does NOT indicate *where* the card was compromised. To do this, we need to look into the *non-fraudulent* purchases of the victims and see if there are any patterns. 

To find the source of the card compromise, we need to trace the *history* of purchases for the compromised cards. In practice, we can keep track of all visited companies and cities *before* the first fraudulent purchase occurred. Then, *count* how many times a single company-city combinations have occurred in the history of the purchases. This will likely need to be programmed to work, as there are 10K rows of data and 100s of cards.

A single company-city pair stands out with 23 occurrences in the data: McDonald's in Yakima. The next closest is 1, making this a major outlier. Because of this, we can assume that the credit card skimmer is located at the McDonald's in Yakima.

An alternative way that students might try is looking at ONLY the single transaction before the fraud. This is on the correct track but the data was made intentionally to prevent this solution from working. McDonald's only has a single case of being used directly prior to fraud. If students present this solution as not working then encourage them with the idea from above to use *more* data associated with the history

Flag: McDonald's-Yakima