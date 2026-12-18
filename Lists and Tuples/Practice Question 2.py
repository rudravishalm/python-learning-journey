# WAP to check if a list contains a palindrome or not 

list1 = [1,2,1]
list2 = [1,2,3]

copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 == list1) :
    print("List1 is palindrome")

else :
    print("List1 is not palindrome")