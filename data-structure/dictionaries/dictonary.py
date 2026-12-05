# Empty dictionary
my_dict = {}

# Dictionary with data
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

# Different ways to create
scores = dict(math=95, english=87, science=92)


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