numbers = [2, 5, 3, 2, 8, 5, 9, 3]

duplicate = []
seen = set()

for num in numbers:
    if num in seen:
        if num not in duplicate:
            duplicate.append(num)
    else:
        seen.add(num)        
    
print(duplicate)    