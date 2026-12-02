from abc import abstractmethod, ABC

def modify(x: list[int]) -> None:
    x[0] = 5

def main() -> None:
    x = [100]
    modify(x)
    print(x[0]) # Prints 5

    y: list[str] | None = ['Hello', 'World']
    if y is not None:
        print(len(y))

if __name__ == '__main__':
    main()



# Suppose p1 refers to a Person, with an attribute age, which refers to 25

# copy.deepcopy(p1) creates a copy of that object (a NEW Person object), with an
# attribute age, which refers to a NEW integer object, also with value 25
# (deep copy)

# copy.copy(p1) creates a copy of that object (a NEW person object), but its
# internal age attribute refers to the SAME integer object as p1.age
# (shallow copy)

# p2 = Person()
# p2.age = p1.age # They "share" age
# p2.hair_color = copy.deepcopy(p1.hair_color)

