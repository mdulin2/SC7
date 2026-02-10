## Int to Float Solution 
The floating point format has three components, which are stored in the following bits:
- Sign - 1 bit
- Biased exponent - 8 bits
- Mantissa (decimal portion) - 23 bits

The proper solution is 3242459136 or 2^31 + 2^30 + 2^24 + 2^22 + 2^18 but we will work backwards to get it. Before using the exponents above, we will convert the decimal number to binary then to the IEEE 754 format.
First, convert the number from decimal to binary. This can be done by hand or in Python. In binary, the number is -1100.01. Once we have this in binary, convert it to scientific notation for binary - -1.10001 x 2^3.
Now, we need to convert the bits to the IEEE 754 format. First, the sign bit is a 1 because it's a negative number. Next, because of the bias on the exponent, we need to add 127 to the exponent of 3 for 130. Finally, the mantissa is the extra numbers at the end of it from right to left. So, 10001 in binary then padded with zeros until the end.
2^31 is for the sign bit. 2^30 + 2^24 is for the exponent with a total of 8 bits. Finally, we have the mantissa. We have already used for the first 9 bits - from 2^31 to 2^23. So, the next value in line is 2^22. To convert the binary decimal points to the exponent format, it is 2^22 + 2^18 is the mantissa at the end for 23 bits. If we add these all together, we get 3242459136.
Flag: SC6{fl0ats_fl0ats_floats!!}
