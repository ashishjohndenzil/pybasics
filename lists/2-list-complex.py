students=[
    {
        "name": "Alice",
        "standard": 10,
        "marks":
        {
            "math": 85,
            "science": 90,
            "english": 88
        },
        "phone": 1234567890
    },
    {
        "name": "Bob",
        "standard": 9,
        "marks":
        {
            "math": 78,
            "science": 82,
            "english": 80
        },
        "phone":  1234555555
    }
]
print("STUDENT DETAILS:")
print("--------------------------------")

for i in range(len(students)):
    print("Name: %s" % students[i]["name"])
    print("Standard: %d" % students[i]["standard"])
    print("Mark in math: %d" % students[i]["marks"]["math"])
    print("Mark in science: %d" % students[i]["marks"]["science"])
    print("Mark in english: %d" % students[i]["marks"]["english"])  
    print("Phone number: %d" % students[i]["phone"])
    print("--------------------------------")
