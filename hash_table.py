"""
HASH TABLE (DICTIONARY)
Provides fast lookup using key-value pairs
"""

class HashTable:
    def __init__(self):
        self.table = {}

    def insert(self, key, value):
        self.table[key] = value

    def search(self, key):
        return self.table.get(key, "Not found")

    def display(self):
        print(self.table)


if __name__ == "__main__":
    ht = HashTable()
    ht.insert("name", "John")
    ht.insert("course", "IT")

    print("Name:", ht.search("name"))
    ht.display()
