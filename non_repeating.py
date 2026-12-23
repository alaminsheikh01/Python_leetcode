text = "aabbcdeff"

frequency = {}

# count the char
for char in text:
    frequency[char] = frequency.get(char, 0) + 1
    
# find the first non-repeating character
for char in text:
    if frequency[char] == 1:
        print(char)
        break
    
    
