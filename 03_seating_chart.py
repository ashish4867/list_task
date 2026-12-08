seat = [
    ["Empty", "Empty", "Empty", "Empty"],
    ["Empty", "Empty", "Empty", "Empty"],
    ["Empty", "Empty", "Empty", "Empty"]
]

name=input("Enter your name:")
row=int(input("Enter your row:"))
seat_no=int(input("Enter your seat no.:"))

seat[row-1][seat_no-1] = name
print("Seat assigned successfully!")
print("Current seating chart:")
print(seat)