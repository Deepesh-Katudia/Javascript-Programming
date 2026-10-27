x = 5   #integer
y = 5.0  #float
z = "hello" #string
a = True # boolean
nothing = None #Nonetype, not null

print(type(nothing))
print(int("42") + 3)


## Strings

name, score = "Deepesh", 90

f"{name} score {score:.1f}" # string literals 
print(f"{name} score {score:.1f}")

### if else 

if score > 90:
    grade = "A"
elif score > 80:
    grade = "B"
else:
    grade = "C"


low = list(range(5))
print(low[2:])
print(low[::2]) # every alternate element 

print(low)

def main():
    # Print a greeting to the terminal
    phrase = "Hello, World!"
    print(phrase)
    
    # Count only the alphabetic characters in the phrase
    letter_count = sum(1 for char in phrase if char.isalpha())
    print(f"This phrase contains {letter_count} letters.")

if __name__ == "__main__":
    main()





