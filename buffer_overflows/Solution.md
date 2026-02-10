# Solutions 
- This is a list of solutions to various *buffer overflow* challenges. 
- This is meant to ease students into the area, instead of drowning them on redirecting execution right away

## Dead 
- A little bit more tricky! 
- The overflow is the same as before, with the same stack setup. The ``my_string`` field of the struct overflows into ``special_int`` after 32 bytes. This is because the string itself is 32 bytes. 
- But, instead, we are using the overflow to **set** the integer value to a specific value! The char array is 32 byets long. Then, the integer is 4 bytes long.
- There are two main tricks to this: 
	- Writing the bytes properly 
	- Endianness
- Writing bytes: 
	- We are trying to write the integer 0xdeadbeef into memory.
	- The hex stream \xef is not a normal character. So, how do we write this? 
	- In Python (Python 2 at least) you can write escaped bytes with hex codes. 
	- Python example: print "\xef" 
		- This would print the literal byte 0xef
	- Common: 
		- Students will try to print the literal 0xdeadbeef. This will not work because this is intertuped as an integer.
- What is endianness? 
	- The ordering in which bytes are organized in memory. x86 is little Endian, meaning that the least significant byte appears first.
	- So, with 0xdeadbeef, we need to write this in the following way: 0xefbeadde. 
	- Remember, we are writing BYTES. 0xef is a SINGLE byte still.
- Final payload:
	- `python3 -c "import sys; sys.stdout.buffer.write(b'A' * 40 + b'\xef\xbe\xad\xde')" | ./dead`
	- Prints the proper bytes (with the Python hex escaping) and prints it in the proper Endinness.

## ret2win
- The concept is the same as the previous challenge for endianness and overflowing a pointer. But, this time, we are overwritting the EIP (instruction pointer) of the location. 
- The stack contains other important data relating to the previous stack frame: base pointer, stack pointer and instruction pointer. 
- If we can change the instruction pointer to be ``print_flag()`` then we can redirect the flow of execution! 
- The overflowing into the ``int`` is 32 bytes. 4 bytes through the int. Then, we have to care about the rest of the information on the stack. 
- Difference between ``&my_data`` and the location of the old IP is (0xffffd65c - 0xffffd62c) = 0x30. This is a total of 12 bytes more until the overflow. 
	- When ``leave()`` is called, this puts in the proper ebp from the previous frame is recovered. Additionally, there are two other bytes there that I am not sure about. 
	- The best way to find this offset is to *pause* at the first instruction of the function. 
	- Then, look at the stack pointer and you'll see the old EIP.
	- Compare this with the pointer to ``&my_data``. 
	- Subtract these pointers to get the amount of bytes to write. 
- Overflowing for 0x30 bytes will get us to the EIP. 
- Set this to the address of ``win()`` like the previous challenge to get the flag.

```
python3 -c "import sys; sys.stdout.buffer.write(b'A' * 32 + b'B' * 4 + b'C' * 12 + b'\x56\x88\x04\x08')" | ./ret2win
```
