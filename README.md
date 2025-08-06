# p3-python

Includes a series of challenges testing Python basics and data structures.

## Challenge 1

Create a function that gives a personalized greeting. This function takes two parameters: name and owner.

- Use conditionals to return the proper message:

``` python

name equals owner	'Hello boss'
otherwise	'Hello guest'

```

---

## Challenge 2

You need to write a function, that returns the first non-repeated character in the given string.

If all the characters are unique, return the first character of the string.
If there is no unique character, return null in JS or Java, None in Python, '\0' in C.

You can assume, that the input string has always non-zero length.

Examples

``` python

"test"   returns "e"
"teeter" returns "r"
"trend"  returns "t" (all the characters are unique)
"aabbcc" returns null (all the characters are repeated)

```

---

## Challenge 3

There are two lists, possibly of different lengths. The first one consists of keys, the second one consists of values. Write a function createDict(keys, values) that returns a dictionary created from keys and values. If there are not enough values, the rest of keys should have a None (JS null)value. If there not enough keys, just ignore the rest of values.

### Example 1: 

```python

keys = ['a', 'b', 'c', 'd']
values = [1, 2, 3]
createDict(keys, values) # returns {'a': 1, 'b': 2, 'c': 3, 'd': None}

``` 

### Example 2: 

```python

keys = ['a', 'b', 'c']
values = [1, 2, 3, 4]
createDict(keys, values) # returns {'a': 1, 'b': 

```