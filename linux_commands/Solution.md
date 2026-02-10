## Solutions

### Cat and Mouse 
Login to the machine using `cat@xxxx.com` with the password `cat`. Run the command `cat flag.txt` to get the flag. 

Flag: SC7{catsCanMeows2342342342342342342432342}

### Hidden String 
The binary `binary` is a compiled C binary with the flag inside of the program. Run the command `strings binary` to output a list of all ASCII strings in the program. One of these will be the flag. For extra precision, use `strings binary | grep 'SC7'`.

Flag: SC7{the0ldestTrickInTheB0ok}


### Unique String 
The file `flags.txt` contains a large amount of SC7 flag formatted strings. However, one of the formatted strings ONLY appears once in the file. The command `uniq` is great for solving this problem. 

Use the command `cat flags.txt | sort | uniq -c` to get a list of the strings that appear in the program. One of these will only occur a single time. That is the flag. 

Flag: SC7{z7Tq9Lp4VxQ2s8H}