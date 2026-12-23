# number = [10,5,8,20,15,20]

# supposed we need to find 15

# first we need to found largest number then second largest number so far.

numbers = [10,5,8,20,15,20]

largest = None;
second_largest = None;

for num in numbers:
    print("numbers:",num)
    
    if largest is None or num > largest:
        second_largest = largest
        largest = num;
        
    elif num != largest and (
        second_largest is None or num > second_largest
    ):
        second_largest = num
        
print(second_largest)        