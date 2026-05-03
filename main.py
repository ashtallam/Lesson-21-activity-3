L=[4,5,1,2,9,7,10,8]
print("Original list is:", L)

count=0

for i in L:
    count+=i
print("The sum of the numbers is:", count)

avg=count/len(L)
print("The average of the numbers is:", avg)

L.sort()

print("The smallest number is:", L[0])
print("The largest number is:", L[-1])