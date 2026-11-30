# Palindrome Verifier
#
# Write your solution inside main()

def main():
    letter =[]
    value =input ("Please enter a random word: ")
    for i in value.lower():
        if i.isalnum():
            letter.append(i)
    if letter == letter[::-1]:
            print("It is a palindrome !")
    else:
            print("It is not a palindrome !")
    val1 = input("Try to put anagrams letter 1: ")
    val2 = input("Try to put anagrams letter 2: ")
    cleaned1 = ""
    cleaned2 = ""
    for i in val1:
        if i.isalnum():
            cleaned1 += i
    for i in val2:
        if i.isalnum():
            cleaned2 += i
    if sorted(cleaned1.lower()) == sorted(cleaned2.lower()):
        print("It is an anagram !")
    else:
        print("It is not an anagram !")

    
if __name__ == "__main__":
    main()
