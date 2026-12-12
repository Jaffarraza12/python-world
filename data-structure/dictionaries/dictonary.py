# Empty dictionary
my_dict = {}

# Dictionary with data
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

#result = {k:v for k,v in person.items() if k == "age" and v == 30}



# Different ways to create
#scores = dict(math=95, english=87, science=92)


#Accessing values


# Safer with get()
#print(person.get("email"))


# Add or update

#person["email"] = "alice@example.com"
#person["age"] = 31


# Remove
#del person["age"]
#person.pop("city")


#Dictionary methods



# Check if key exists
if "email" in person:
    print("Name found!")

# Dictionary of dictionaries
students = {
    "ali": {"age": 20, "grade": "A"},
    "raza": {"age": 21, "grade": "B"},
    "taqi": {"age": 19, "grade": "A"},
    "taha": {"age": 22, "grade": "C"}
}
#{name:info for name,info in students.items()}








