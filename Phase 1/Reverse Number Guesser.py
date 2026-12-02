# Reverse Number Guesser (Binary Search)
#
# Write your solution inside main()

def main():
   low = 1
   high = 100 
   print("Please think of a random number and i would try to guess")
   guess = 50
   answer = input("Is it guess 50 {Y/N}?")
   while answer.lower() == "n":
    value = input("Is the number lower or higher?(L/H)")
    if value.lower() == "l":
        high = guess - 1 
    elif value.lower() == "h":
        low = guess + 1
    guess = (low + high) // 2
    answer = input(f"Is it {guess} Y/N?")
   print("Thats ez bruh")
        
   



if __name__ == "__main__":
    main()
