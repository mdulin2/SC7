## Ghostwritten
Find the website https://www.cyberrealmtcg.com/ via searching for the game. Look up the 'Mr. Ghost' on LinkedIn to find their profile. You’ll see claims of being connected to or sharing “exclusive” Cyber Realm rulebook updates (v2.0 and v2.1). In the posts, click the gofile.io mirror links (or scan the QR code if shown). Down these.

Inspect the first document (v2.1) Open v2.1.pdf → Read the rules (nothing obvious) → Check file metadata/properties. Or use an online metadata viewer/exiftool. You’ll find a fake/teaser flag like SC6{try_harder} — this tells you to keep looking.

Inspect the second document (v2.0). Repeat the metadata check on v2.0.pdf The real flag is hidden there (e.g., in Author, Comments, or custom properties). 

Flag: SC6{RTFM_Rules_Matter_U0M2e0N5YmVyUmVhbG1}

## Where Signals Converge
Connect the persona from Challenge 1. You already know "Mr. Ghost" from the LinkedIn profile.
The challenge mentions his Mastodon handle @Ghostinthewires (or you can search Mastodon directly for "Ghostinthewires" + "Cyber Realm"). Visit Ghost's Mastodon profile. Go to his profile page on the relevant Mastodon instance.

Scroll through his recent posts. You will see many things. One very recent post saying: "Weird, my comment from earlier vanished must be a glitch in the matrix." So, we need to identify the post with the "vanished" comment. Use the Wayback Machine to recover the deleted comment.

Go to https://archive.org/web/ and paste the direct Mastodon post URL into the search bar. This shouldn't be an invidual post but the entire profile. You’ll see a captured snapshot. The comment says
"Flag 2 was just leaked in the comments section of the photo I stole from Cyber Realms Instagram page."

So, go to cyber realms instagram page. No account is needed, if you go into incognito mode and right click the image or post into a new page it bypasses that and allows you to view comments. The first image has a comment with the flag on it. 

Flag: SC6{WhatHappensInVegas_StaysOnTheInternet_UQ0dfRmxhZ18zX0}

## Forbidden Card 
Go to https://cyberrealmtcg.com (discovered or reinforced from prior challenges and the description's emphasis on "The Basics"). Go to the basics page and Open Developer Tools (Press F12 or Ctrl+Shift+I (Chrome/Firefox) to open Dev Tools). Switch to the Console tab. You will see a special message:
"Welcome to the Cyber Realm! Spokane Cyber Cup explorers only. (Hint: follow the path to cyberrealmtcg.com/osint) I see you poking around... see you IRL."

Visit the URL, which has the baord game in it. The page displays: "SC6 OSINT Challenge 3 (OSINT)". Enter the digital game. You now have access to a full 60-card digital deck you can browse. Search the deck thoroughly. Most cards look normal, but 8 special/anomalous cards stand out they have unusual "value" fields, alt text, or hidden attributes containing Base64 strings. Collect the Base64 fragments. Note down the 8 strings you find:
NvbXBsZXRlIX0= ← this is the correct one (the "forbidden card" value). (The first 7 are red herrings that decode to teasing messages like "Go try again", "Almost!", "Keep Looking!", etc.)

Now, we need to assemble the master flag. Combine the correct fragment with the partial components you collected from Challenges 1 and 2: Full Base64 string:
U0M2e0N5YmVyUmVhbG1UQ0dfRmxhZ18zX0NvbXBsZXRlIX0= Decode the base64 to get the flag. This may take a few tries to get correct. 

Flag: SC6{CyberRealmTCG_Flag_3_Complete!}