## Overview
- Your phones, computers and many other things communicate via wireless signals that are invisible. It turns out, if you look hard enough with the proper equipment, you can see these! This series of challenges is about *decoding* simple wireless signals. 
- Each challenge will give you a set of *images* which are the output of a spectrogram so that you don't have to install lots of tools.
- In the spectrogram, the Y axis is the frequency, the X axis is time and the *color* is the *amplitude* of the frequency. 
- The first set of bits for the length 7 barker code of `1,1,1,0,0,0,1,0` to help you get tuned in on what's going on with the modulation scheme. 
- The format of the flag is the same as normal. To get the flag, take the decoded bits and change them to an ASCII string from binary. 
- The bigest hint is that after the barker code, the next character will always be a captial `S`. For tuning if you're doing this properly, always check that the first character you decode is an S.

## Challenge 1 - OOK
- The challenge is using a form of encoding called *on-off keying*. If there is a signal, then it's a 1. If there is no signal, then it's a 0. On or off!
- Download the files. Each image contains a single byte of data.

## Challenge 2 - Let's Get Freqy
- There are three parts of the signal that can be *modified* in order to change the data going across:
    - Amplitude (OOK is an example of this)
    - Frequency
    - Phase
- This challenge is a modulation scheme called *Frequency Shift Keying* (FSK). When the frequency is *higher* the data is a one. When the frequency is *lower*, it is a zero. 
- To get the flag, decode it using the FSK modulation scheme into binary then turn the binary to ASCII.
- Download the files. Each image contains a single byte of data. If you see an extra zero at the end of the image, just remove it.


## Challenge 3 - More Than One Bit
- The challenge is using a form of encoding called *on-off keying*. If there is a signal, then it's a 1. If there is no signal, then it's a 0. On or off!
- The first set of bits for the length 7 barker code of `1,1,1,0,0,0,1,0` to help you get tuned. 
- For redudancy, a 0 or 1 doesn't actually mean a 0 or 1! Sometimes, an actual zero or one is encoded using more than one bit in the signal. Figure out A) what modulation scheme this is using (OOK or FSK) and B) how a single bit is encoded to get the flag.
- Download the files. This time, the data is a *continuous* stream of captures instead of a single byte per capture. You will need to be a little bit more craft this time :)

