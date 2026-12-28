# # Question 1. Ask for a word and print its length, its first letter and its last letter.

# wrd = str(input("Enter your word ==> "))

# print(len(wrd))
# print(wrd[0])
# print(wrd[len(wrd)-1])

# # Question 2.  Check whether a word is a palindrome (reads the same backwards).

# wrd2 = str(input("Enter your word ==> "))

# if (wrd2 == wrd2[::-1])
#     print("The word is palindrome")

# else :
#     print("The word is not palindrome")

# # Question 3 . Count the number of vowels (a, e, i, o, u) in a sentence.

# wrd3 = str(input("Enter your word ==> "))

# count_for_a = wrd3.count("a")
# count_for_A = wrd3.count("A")
# count_for_e = wrd3.count("e")
# count_for_E = wrd3.count("E")
# count_for_i = wrd3.count("i")
# count_for_I = wrd3.count("I")
# count_for_o = wrd3.count("o")
# count_for_O = wrd3.count("O")
# count_for_U = wrd3.count("U")
# count_for_u = wrd3.count("u")
# # Question 4. Take a full name and print the initials.

# name_1 = str(input("Enter your first name ==> "))
# name_2 = str(input("Enter your second name ==> "))

# capitalized_1 = name_1.capitalize()
# capitalized_2 = name_2.capitalize()

# print(capitalized_1[0],".",capitalized_2[0])


# # Question 5. Replace every space in a sentence with a dash

str_1 = str(input("Enter your word ==> "))
replace = str_1.replace("","-")
print(replace)

# # Question 6. Count how many times each letter appears in a word and print the results

