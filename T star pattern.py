print("----The alphabet T star type pattern-----")
rows = int(input("Enter the T star pattern rows: "))

for i in range(rows):
    for j in range(rows):
        
        if i == 0 or j == rows // 2:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()