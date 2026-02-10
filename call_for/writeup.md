# Call For
Given 1 call of any function with a name composing of `a-z A-Z` you somehow have to get the flag. The first step is spawning into an interactive shell by using `help`, spawning the python help utility. From here inserting `__main__` will leak all of the variables defined in the main scope, as well as their values. This contains the flag.

```
Who you gonna call? help
help

Welcome to Python 3.10's help utility!

If this is your first time using Python, you should definitely check out
the tutorial on the internet at https://docs.python.org/3.10/tutorial/.

Enter the name of any module, keyword, or topic to get help on writing
Python programs and using Python modules.  To quit this help utility and
return to the interpreter, just type "quit".

To get a list of available modules, keywords, symbols, or topics, type
"modules", "keywords", "symbols", or "topics".  Each module also comes
with a one-line summary of what it does; to list the modules whose name
or summary contain a given string such as "spam", type "modules spam".

help> ?
?
No Python documentation found for '?'.
Use help() to get the interactive help utility.
Use help(str) for help on the str class.

help> __main__
__main__
Help on module __main__:

NAME
    __main__

DATA
    FLAG = 'SC6{W0@h_y0u_br0k3_0ut!}'
    __annotations__ = {}
    c = 'p'
    whitelist = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    who = 'help'

FILE
    /app/chall.py


help>
```

**Flag**: `SC6{W0@h_y0u_br0k3_0ut!}`