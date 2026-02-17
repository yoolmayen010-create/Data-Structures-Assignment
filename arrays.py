"""
ARRAY / LIST DATA STRUCTURE
Stores ordered collection of items.
Python uses dynamic arrays (lists).
"""

def array_demo():
    numbers = [10, 20, 30, 40, 50]

    # Access element
    print("First element:", numbers[0])

    # Add element
    numbers.append(60)

    # Remove element
    numbers.remove(30)

    print("Updated array:", numbers)


if __name__ == "__main__":
    array_demo()
