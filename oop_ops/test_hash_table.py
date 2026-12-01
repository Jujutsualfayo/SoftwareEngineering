# 1. Create a hash table with the default capacity of 8
from hash_table import HashTable
ht = HashTable()

# 2. Initial size is 0
assert ht.size == 0
print("size is 0")


# 3. It has 8 buckets
assert len(ht.table) == 8
assert ht.capacity == 8
print("8 buckets")

# 4. _get_index("Benjamin") returns an index between 0 and 7
index = ht._get_index("Benjamin")
assert 0 <= index <= 7
print("index in range:", index)

# Bonus: same key gives the same index every time
assert ht._get_index("Benjamin") == ht._get_index("Benjamin")
print("deterministic")