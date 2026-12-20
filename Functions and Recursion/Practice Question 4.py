# WAP to print elements of list in a single line 

cities = ["Delhi", "Noida", "Pune", "Mumbai"]
nums = [1, 2, 3, 4, 5, 6]

def print_length(list) :
    for items in list :
        print(items, end=" ")
        
print_length(cities)