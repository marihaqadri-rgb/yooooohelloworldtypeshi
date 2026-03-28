def square_numbers(numbers):
	square = []
	for number in numbers:
		square.append(number*2)
	return square
    
def main(): 
	numbers = [1, 2, 3, 4]
	result = square_numbers(numbers)
	print(result)
   
main()