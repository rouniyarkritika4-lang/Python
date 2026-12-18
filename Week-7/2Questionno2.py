'''An anagram is a word that contains same
characters in different order, such as silent and
listen or schoolmaster and theclassroom. Write a
function that takes a word as input and determines
whether it is a palindrome or not.'''


def is_anagram(word1, word2):

    w1 = word1.replace(" ", " ").lower()
    w2 = word2.replace(" ", " ").lower()


    if len(w1) != len(w2):
        return False
    
    for letter in w1:
        if w1.count(letter) != w2.count(letter):
            return False
        

    return True

#input
print(is_anagram("silent","listen"))
print(is_anagram("schoolmate","classmate"))

