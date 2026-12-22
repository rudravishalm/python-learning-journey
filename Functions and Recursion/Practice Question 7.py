# Write a recursive function to print all elements in list 

def print_list(list , idx = 0) :
    if(idx == len(list)) :
        return 
    print(list[idx]) 
    print_list(list, idx + 1) 

fruit = ["Mango", "Litchi", "Apple", "Banana"]
print_list(fruit)
    