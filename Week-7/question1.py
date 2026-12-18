'''Write a function that takes a word as input and counts the number of 
vowels and consonants in the word.'''

def count_vowel_consonant(s):
    word = "aeiou"
    vowel_count = 0
    consonant_count = 0


    s = s.lower()
    for char in s:
        if char.isalpha():             # Check if the character is an alphabet
            if char in word:
                vowel_count += 1
            else:
                consonant_count += 1
    return vowel_count, consonant_count

# Input
word = input("Enter a word: ")

vowels, consonants = count_vowel_consonant(word)
print("Number of vowels: ", vowels)
print("Number of consonants: ", consonants)
