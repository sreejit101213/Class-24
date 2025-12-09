import array as arr
a = arr.array ( 'i', [1, 2, 3])
print ("\nThe newly created array is : ", end =" ")
for i in range (0, 3):
    print (a[i], end =" ")
print ()

b = arr.array ('d', [2.5, 3.2, 3.3])
print ("\nThe newly created array is : ", end =" ")
for i in range (0, 3):
    print (b[i], end =" ")
print ()

a.insert (1, 4)
print ("\nThe array after insertion is : ", end =" ")
for i in range (0, 6):
    print (i, end =" ")
print ()

b.append (4.4)
print ("\nThe array after insertion is : ", end =" ")
for i in range (0, 4):
    print (b[i], end =" ")
print ()

print ("\nThe first element of the array is : ", a[0])
print ("\nThe last element of the array is : ", b[-1])
