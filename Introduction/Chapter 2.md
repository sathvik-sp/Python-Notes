# Classes and Objects

## Class

A **class** in Python represents a blueprint or master copy using which *n* number of objects can be created.

### Syntax

```python
class ClassName:
    pass
```

---

## Naming Convention for Classes

- The first character of the class name should always be in **uppercase** (recommended).

**Example**

```python
class Mobile:
    pass
```

- If the class name contains multiple words, follow **Camel Case**.



---

# Identifiers (Rules in Python)

## 1. Class Names

- All class names in Python should start with an uppercase letter.
- If the class name contains more than one word, the first character of every word should be uppercase (Camel Casing).

---

## 2. Variables and Methods

- Variable names and method names should be in lowercase if they contain a single word.
- If they contain multiple words, follow camel casing.

### Example

```python
class Mobile:

    price = 10000
    mobileName = "iPhone"

    def call():
        pass

    def textAFriend():
        pass
```

Here,

**Variables**

- `price`
- `mobileName`

**Methods**

- `call()`
- `textAFriend()`

---

## 3. No Spaces

There should not be any spaces in:

- Class names
- Variable names
- Method names

---

## 4. Numbers

- An identifier should not start with a number.
- Numbers can appear in the middle or at the end of an identifier.

**Correct**

```python
student1
emp2025
```

**Incorrect**

```python
1student
```

---

## 5. Special Characters

Special characters should not be used in an identifier except the underscore (`_`).

**Correct**

```python
student_name
```

**Incorrect**

```python
student-name
student@name
```

---

## 6. Keywords

Identifier names should not be declared using Python keywords.

**Incorrect**

```python
class = 10
```

---

# Keywords

Any inbuilt word defined in a programming language is considered a **keyword**.

---

# Objects

An **object** represents a real-time entity which consists of two important things:

1. States
2. Behaviour

- Object creation in Python happens during execution time.
- The process of execution is taken care of by the PVM (Python Virtual Machine).
- All objects in Python are created by the PVM using the respective logic in the memory space known as **Heap**.
- Once the object is created, the PVM assigns a name and an address to it.
- The address of a Python object is in the form of a hexadecimal value.

### Example

```python
class Mobile:
    pass

mobile = Mobile()
```

> **Note:** The class name and object name must always be the same (standard way).

---

# States and Behaviour

## States

States represent the features of an object.

**Real-time Examples**

- Price of a mobile
- Brand of a car

Technically, states are represented using **variables**.

---

# Variables

A variable in any programming language is an important component that helps in storing data.

### Syntax

```python
variable_name = data
```

### Example

```python
x = 10
y = 10.1
name = "Vivet"
z = 'a'
```

---

# Scope of Variable

The scope of a variable represents the space or region in a program where the variable is declared and can be accessed.

There are two major scopes of variables:

1. Global Scope
2. Local Scope

---

## Global Scope

Any variable declared outside the class scope is known as a **Global Scope Variable**.

---

## Local Scope

Any variable declared inside a function represents a **Local Scope Variable**.

### Example

```python
class Car:

    def printVariableName():
        variableName = "Maybach"

Car()
```

---

## Note

- Global scope variables can be used anywhere in the program.
- Local scope variables can be used only within the scope in which they are declared.

#
# Instance

An **Instance** represents an object in any Object-Oriented Programming Language (OOP).

- The object is derived from a class; hence, it is an **instance of a class**.

---

## Types of Variables

There are two different types of variables:

1. Instance Variable
2. Class Variable / Static Variable

---

# Instance Variables

An **instance variable** is a variable that gets its life only after the object creation (Instantiation). Such variables are known as **Instance Variables**.

- Instance variables are created using the `self` keyword inside the `__init__()` constructor (default constructor).
- `self` is a keyword which represents ref of an object
- we declare and assign the values for the instance variable using self keyword
- The `__init__(self)` constructor is responsible for initialization and instantiation of an object.

> **Note:** 
> - `__init__` is invoked after object creation.
> - Initialization -> Assigning the value 
> - Instantiation -> Object creation

---

## Syntax

```python
class ClassName:

    def __init__(self):
        self.variable_name = value
```

---

## Example

```python
class Mobile:

    def __init__(self):
        self.price = 10000
        self.brand = "Samsung"

mobile = Mobile()

print(mobile.price)
print(mobile.brand)
```

**Output**

```text
10000
Samsung
```

---

## Key Points

- Instance variables are created only after object creation.
- Instance variables are declared using the `self` keyword.
- The `__init__()` constructor is used for initialization.
- Each object has its own copy of instance variables.

---
# Class Variable (Static Variable)

A **class variable** is a variable defined within the class scope.

- Class variables are declared directly inside the class body.
- Class variables are also known as **Static Variables**.
- All the class variables are stored in the **Heap Memory** and can be accessed using the class name and object reference.

---

## Syntax

```python
class ClassName:

    variable_name = value
```

---

## Example

```python
class Mobile:

    # Class Variable / Static Variable
    company = "Samsung"

    def __init__(self):
        self.price = 10000

mobile1 = Mobile()
mobile2 = Mobile()

print(mobile1.company)
print(mobile2.company)

print(Mobile.company)
```

**Output**

```text
Samsung
Samsung
Samsung
```

---

## Key Points

- Class variables are declared inside the class body.
- Class variables are also called **Static Variables**.
- A single copy of the class variable is shared by all the objects of the class.
- Class variables can be accessed using:
  - Object Reference
  - Class Name

#
# Difference between Instance Variable and Class Variable

| Instance Variable | Class Variable |
|-------------------|----------------|
| Created after object creation | Created within the class scope |
| Declared using `self` | Declared directly inside the class |
| Each object has its own copy | Shared by all objects of the class |
| Created inside `__init__()` | Created inside the class body |

---

## Example

```python
class Mobile:

    # Class Variable
    company = "Samsung"

    def __init__(self):
        # Instance Variable
        self.price = 10000

mobile1 = Mobile()
mobile2 = Mobile()


print(mobile1.company) //Samsung
print(mobile1.price) //10000

print(mobile2.company) //Samsung
print(mobile2.price) //10000
```