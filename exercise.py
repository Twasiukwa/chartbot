import datetime
print("welcome to this")
username = input("write ")
birth = int(input("enter birth year "))
currentdate = datetime.date.today()
currentyear_alone = currentdate.year
age = currentyear_alone - birth
print("hello", username + "your age is", age)