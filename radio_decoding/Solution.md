
## Solution 1 - OOK 
- The *green line* is **on** in the images for a one and **off** for zero. Going through and finding all of the 0s and 1s is tedious but not too hard to do. The easiest way to do this is to open the images one after another and write everything down bit by bit. Cropping the shortest green line and using that as the *reference* number bit helps for consistency as well. 
- The beginning and end have a sequence of 11100010 as well just to make it easier to see. These should not be included in the answer. Convert binary to ASCII to get the flag. 
- Flag: SC6{things_are_OOK}

## Solution 2 - Let's Get Freqy
- In the pictures, the y axis is *frequency* and the *color* is the amplitude. Compared to the previous challenge, the green line is always there. So, the *frequency* is the only thing that's changing. Since it's the only thing that's changing, it must bs FSK. 
- If the green line is high, then it's a one. If the green line is low, then it's a zero. Cropping the shortest green line and using that as the *reference* number bit helps for consistency as well. 
- Once they have gathered the bits, strip off the Barker code (11100010) at the beginning and end of the data then convert the binary to ASCII. 
- Flag: SC6{hmm_freqy}

## Solution 3 - More Than One Bit
- This is the same as the first in the series - it's using OOK. The main difference is that instead of a zero meaning a zero and a one meaning a one, it takes **four** bits to create a single real bit to decode. 
- In this case, a 0 is represented with the sequence of `1100` and a 1 is represented with `1011`. To discover this, look at the decoded bits (excluding the Barker Code) and you will see an obvious pattern of only those two sequences over and over again. From this, we can deduce that there is another method of encoding being done here, since the repeating of this data wouldn't make sense. Hence, these two values must be a zero and one respectively.
- To figure out which is the zero and which is the one, just try mapping each of them and convert it to ASCII. 50% chance to work first try.
- This is almost exactly what I (Max) have done when reverse wireless signals in the past and did this exact thing in the ICS CTF even.
- Flag: SC6{4to1}
