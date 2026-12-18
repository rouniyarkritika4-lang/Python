aayush_Hobbies = {"Reading" ,"Coding" , "Hiking", "Photography"}
Iyush_Hobbies = {"Gaming" , "Coding" , "Music", "Hiking"}

#find and print the hobbies that are common in both
common_hobbies = aayush_Hobbies.intersection(Iyush_Hobbies)
print(common_hobbies)

#find and print the hobbies that are unique to Aayush and iyush
unique_hobbies = aayush_Hobbies.symmetric_difference(Iyush_Hobbies)
print(unique_hobbies)

#find and print hobbies that aayush has but iyush doesn't have
aayush_unique_hobbies = aayush_Hobbies.difference(Iyush_Hobbies)
print(aayush_unique_hobbies)