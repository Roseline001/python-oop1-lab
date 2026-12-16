#!/usr/bin/env python3

class Coffee:
    def __init__(self, size, price):
        # size and price must be given when creating a Coffee
        self.size = size    # goes through the setter below
        self.price = price

    # Property: size
    def get_size(self):
        return self._size

    def set_size(self, size):
        # Only accept one of the three allowed sizes
        if size in ["Small", "Medium", "Large"]:
            self._size = size
        else:
            print("size must be Small, Medium, or Large")

    size = property(get_size, set_size)

    def tip(self):
        print("This coffee is great, here’s a tip!")
        self.price += 1
