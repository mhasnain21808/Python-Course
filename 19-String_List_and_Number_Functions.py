# Day 19 String , List and Number Functions 

# String Functions
text = "Banana"
print(text.count("a"))

print("Hello.py".endswith(".py"))

print("Sales_Report_csv".startswith("Sales"))

print("123".isdigit())
print("ABC".isalpha())
print("1a3".isalnum())

print("Line 1 \nLine 2 \nLine 3")

print("Line 1 \nLine 2 \nLine 3".splitlines())



#List Function
nums = [2,6,4,9,5,3]
nums.sort()
print(nums) 

fruits = ["banana","Apple","Mango"]
print(sorted(fruits))

marks = [10,20,30]
print(min(marks),max(marks),sum(marks))

mylist = [1,2,4,5,3,1,5]
print(mylist.count(1))
print(mylist.index(4))

a = [1,2]
b = [3,4]
a.extend(b)
print(a)

# Number Functions
print(round(3.473,2))
print(abs(-50))
print(pow(3,4))
print(divmod(10,3))
print(sum([5,5,5],5))

# Practical Examples
products = ["  mobile","LaPtop  ","TABLET"]
clean=[p.title().strip() for p in products]
clean.sort()
# print(clean)

emails = ["abc@gmail.com","xyz@yahoo.com"]
domains = [mail[mail.find("@")+1:] for mail in emails]
print(domains)

mobiles = ["9129272801","1092AB8765","12356"]
valid = [m for m in mobiles if m.isdigit() and len(m)==10]
print(valid)