# Count the notes program

amount = int(input("Enter the amount: "))

notes = [5000, 1000, 500, 100, 50, 20, 10]

print("\nCounting notes:\n")

for note in notes:
    count = amount // note   # how many notes
    amount = amount % note   # remaining amount
    
    if count > 0:
        print(f"{note} x {count}")

