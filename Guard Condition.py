num=15
match num:
    case int() if num>10:
        print("Integer greater than 10")
    case int():
        print("Integer 10 or less")
num=int(input("Enter a number"))
match num:
    case int() if num>10:
        print("Integer greater than 10")
    case int():
        print("Integer 10 or less than 10")
