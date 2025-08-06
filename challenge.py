# challenge 1

def greet(name, owner):
    # Add code here
    # take in two parameters
    # return specialized message depending on whether the name is equal to the owner
    
    if name == owner:
        return 'Hello boss'
    else:
        return 'Hello guest'




# challenge 2

def first_non_repeated(s):
    # Add code here
    # take in a string and count the number of times a character apperas
    # return the character if it only appear one, otherwise return none

    # Store character count 
    charCount = {}
    
    # First, count each character
    for char in s:
        # if the character appears more than once in the string, increase character count
        if char in charCount:
            charCount[char] += 1
        # if car apperas once conut will be 1
        else:
            charCount[char] = 1

    # Second, find the first non-repeated character and return it
    for char in s:
        if charCount[char] == 1:
            return char
    
    return None



    
# challenge 3

def create_dict(keys, values):
    """
    Write your code here.
    """
    # new empty dictionary
    new_dict = {}
    
    # goes through ech key by index
    for i in range(len(keys)):

        # if there's a value at the same position as the key, then use it and add to dictionary, else None
        value = values[i] if i < len(values) else None
        
        # creates the key value pairs in the disctionary
        new_dict[keys[i]] = value
        
    return new_dict     # returns the new dictionary
    
    # lists added to dictionary as key value pairs
    # we need to check the length of keys and values
    # return an ommitted value if the keys are less than values, ignore rest of values
    # if values are less than keys, key = None value
    