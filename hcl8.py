cities = ["Chennai", "Pune", "Madurai"]
cities.append("Delhi")
cities.insert(0, "Mumbai")
cities.remove("Pune")
cities.sort()
print(cities)
print(cities[0], cities[-1], cities[1:3], len(cities))
last = cities.pop()
print(last, cities)

squares = [n * n for n in range(10) if n % 2 == 0]  # list comprehension
print(squares)
print("-----------------------------")
num = [1,2,3,4,5,6,7,8,9]
n =2
rotated=num[-n:]+num[:-n]
print("num2:",rotated)
print("-----------------------")

s = " Ravi Kumar,ravi@MAIL.com,chennai "

name, email, city = s.strip().split(",")

print(email.lower(), city.title(), name.upper())

print(name[0], name[-5:], name[::-1])

print("Order " + str(1001), f"{2449.5:,.2f}", "{} paid {}".format("Ravi", 540))

print("MAIL" in email, email.startswith("ravi"), email.replace("MAIL", "gmail"))

print("-".join(["2026", "12", "15"]), "abc".isalpha(), "42".isdigit())

name[0] = "X" 
print("-----------------------")

a = input("Enter a string: ")

if a == a[::-1]:

    print("Palindrome")

else:

   print("Not a Palindrome")



a1=input("enter first word:")
a2=input("enter second word:")
for i in range(len(a1)):
 if a1[i:i+len(a2)]== a2:
    print("1")
    break
 else:
    print("0")
 
