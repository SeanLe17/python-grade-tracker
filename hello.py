grades = {}
working = True

def average(grades) :
    return sum(grades.values()) / len(grades)

while working:
    grades[input("What's your name?")] = int(input("What's your grade"))
    cont = input("Add another student?")
    if cont == "no":
        working = False


print(grades)
print(average(grades))

    