# Functions

> Create reusable blocks of code

## Building with functions

Functions are reusable blocks of code that do specific tasks. Instead of writing the same code multiple times, you write it once as a function and call it whenever needed. Think of functions like:

- A recipe you can follow multiple times
- A machine that takes input and produces output
- A named shortcut for complex operations

### Why use functions?

- **Don't repeat yourself:** Write code once, use it many times
- **Stay organized:** Break complex programs into smaller pieces
- **Fix bugs easier:** Change code in one place, affects everywhere
- **Test your code:** Test each function separately

### Real-world examples

Functions are everywhere in programming:

- `print()` - displays text (built-in function)
- `len()` - counts items (built-in function)
- `calculate_tax()` - your custom function
- `send_email()` - your custom function

## Defining functions

> Create your own reusable functions

### Your first function

A function is a named block of code that performs a specific task. You define it once, then call it whenever you need that task done.

```python
def greet():
    print("Hello, world!")
    print("Welcome to Python!")

# Call the function
greet()
```

### Function syntax

Every function follows this pattern:

```python
def function_name():
    # Code goes here
    # Must be indented
    pass
```

**Key parts:**

- `def` - keyword that creates a function
- Function name followed by parentheses `()`
- Colon `:` to start the function body
- Indented code block (the function body)

### Naming functions

Follow these rules for function names:

- Use lowercase letters
- Separate words with underscores
- Be descriptive about what it does

```python
# Good names
def calculate_total():
    pass

def send_email():
    pass

def validate_password():
    pass

# Bad names
def func1():  # Not descriptive
    pass

def Calculate():  # Should be lowercase
    pass
```

### Calling a function multiple times

```python
def say_goodbye():
    print("Goodbye!")
    print("See you later!")

# Call it multiple times
say_goodbye()
say_goodbye()
say_goodbye()
```

### Functions with logic inside

```python
def check_weather():
    temperature = 25
    if temperature > 30:
        print("It's hot!")
    else:
        print("Nice weather!")

# Use the function
check_weather()
```

## Variable scope: Local vs Global

Variables in Python have a "scope" - where they can be accessed and used.

### Local variables

Variables created inside a function only exist within that function:

```python
def calculate_price():
    price = 100
    tax = price * 0.1
    print(f"Total: {price + tax}")

calculate_price()  # Total: 110.0

# This fails - price doesn't exist outside the function
print(price)  # NameError: name 'price' is not defined
```

### Global variables

Variables created outside functions can be accessed anywhere:

```python
discount_rate = 0.15  # Global variable

def apply_discount(price):
    discount = price * discount_rate  # Can read global variable
    return price - discount

result = apply_discount(100)
print(result)  # 85.0
```

### Modifying global variables

To change a global variable inside a function, use the `global` keyword:

```python
counter = 0  # Global variable

def increment():
    global counter  # Declare we want to modify the global variable
    counter += 1

increment()
increment()
print(counter)  # 2
```
