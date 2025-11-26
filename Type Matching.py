value="hello"
match value:
    case int():
        print("It's an integer")
    case str():
        print("It's a string")
    case float():
        print("It's a float")
    case _:
        print("Unknown type")
