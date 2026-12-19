# Search for number x in this tuples using loop 
# (1,4,6,8,9,10,12,14,15,17,19)
nums = (1, 4, 6, 8, 9, 10, 12, 14, 15, 17, 19)

x = 36
i = 0
found = False

while i < len(nums):
    if nums[i] == x:
        print("Found")
        found = True
        break
    i += 1

if not found:
    print("Not found")
