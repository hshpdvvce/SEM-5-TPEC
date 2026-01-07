import textwrap
def wrap(string, max_width):
 return textwrap.fill(string, max_width)
string = input("Enter a string: ")
max_width = int(input("Enter max width: "))
print(wrap(string, max_width))