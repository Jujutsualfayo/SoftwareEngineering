class HashTable:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.size = 0
        self.bucket = [None] * capacity 
    def _get_index(self, key):
        hash_value = hash(key)
        index = hash_value % self.capacity
        return index