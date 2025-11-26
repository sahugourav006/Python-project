lst=[1,2,3,4]
match lst:
    case [a,b,c,d]:
        print("Exact match")
    case [1,*rest]:
        print(f"Starts with 1, rest: {rest}")
    case _:
        print("no match")
