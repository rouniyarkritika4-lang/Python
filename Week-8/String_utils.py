'''A custom String utilities module '''

def reverse_string(s):
    '''Return the reverse of the string'''
    return s[::-1]

def count_vowels(s):
    '''Return the number of vowels in the string'''
    vowels = 'aeiouAEIOU'
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count
    
    
    