# Classes

> Bundle data and the functions that work on it

## What is a class?

A class is a **blueprint** for making things. It describes what data a thing has and what it can do. Each thing you make from the blueprint is called an **object** (or **instance**).

## Example

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} says Woof!")

dog1 = Dog("Rex", 3)
dog2 = Dog("Bella", 5)

dog1.bark()   # Rex says Woof!
dog2.bark()   # Bella says Woof!
```

## How it's used

- **`class Dog:`** creates the blueprint. Class names use CapitalWords; function names don't.
- **`__init__`** runs automatically when you create an object, and sets up its starting data.
- **`self`** means "this object". `self.name = name` stores the name on that particular dog, so Rex and Bella each keep their own.
- **Methods** like `bark()` are just functions written inside the class. Their first parameter is always `self`.
- **`Dog("Rex", 3)`** creates an object, and Python calls `__init__` for you.
- **`dog1.bark()`** calls a method. Python passes `dog1` in as `self`, so you don't write it.
