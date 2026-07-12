start_num = int(input("Enter the starting number: "))
end_num = int(input("Enter the ending number"))
odd_squares = []
even_squares = []
for num in range(start_num, end_num + 1):
    square = num * num 
    if square % 2 == 0:
        even_squares.append(square)
    else:
        odd_squares.append(square)
print(f"Odd square numbers: {odd_squares}")
print(f"Even square numbers: {even_squares}")