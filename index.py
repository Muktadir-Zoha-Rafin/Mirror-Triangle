print("Half pyramid pattern of stars (*) :")
n = int(input("enter the number of rows: "))

for i in range(n):
    for j in range(n-i-1):
        print(  " ",end= " "  )
    for m in range(i + 1):
        print("*", end=" ")  
    print()  