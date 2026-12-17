def print_multiplication_table(number, upto = 10):
    print(f"multiplication table for {number}:")
    for i in range(1, upto + 1):
        print(f"{number} x {i} = {number*i}")
def main():
    number = int(input("enter the number to print the multiplication table:")) 
    upto = int(input("enter the number of multiples to display:"))
    print_multiplication_table(number, upto)
if __main__ "__main__" 
     main()  
     