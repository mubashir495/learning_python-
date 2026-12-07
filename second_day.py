start = int(input("Enter starting number of stars: "))
end = int(input("Enter ending number of stars: "))


for i in range(start, end  +1, 1):
    print("ayesha " * i)


table = int(input("Enter the number : "))

for i in range(1, 11):
    print(f"{table} * {11-i} = {table*(11-i)}")



funtion 
A function is a block of code which only runs when it is called.

fname = input("Enter your name: ")
def my_function():
  print("Hello from a function")

my_function()
Type of function is defined using the def keyword, followed by the function name and parentheses. The code block within every function starts with a colon (:) and is indented. 


# funtion with parameter
def my_function(fname):
    print(f"Hello {fname}")

fname = input("Enter your name: ")

my_function(fname)