'''A palindrome is a word or a sequence of
characters which reads the same backward as
forward, such as madam or racecar. Write a
function that takes a word as input and determines
whether it is a palindrome or not.'''


word = input("Enter a Word: ")
def is_palindrome(word):
   
    reversed = ""
    for letter in word:
        reversed = letter + reversed

    if reversed == word:
        return "Yes, It's Palindrome"
    else: 
        return "No, It's not Palindromadame"
    
print(is_palindrome(word))
print()

