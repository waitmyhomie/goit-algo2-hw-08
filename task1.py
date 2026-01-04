import random
import time
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.capacity = capacity
    
    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]
    
    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


def range_sum_no_cache(array, left, right):
    return sum(array[left:right+1])


def update_no_cache(array, index, value):
    array[index] = value


cache = LRUCache(1000)

def range_sum_with_cache(array, left, right):
    key = (left, right)
    result = cache.get(key)
    if result == -1:
        result = sum(array[left:right+1])
        cache.put(key, result)
    return result


def update_with_cache(array, index, value):
    array[index] = value
    keys_to_remove = [key for key in cache.cache.keys() if key[0] <= index <= key[1]]
    for key in keys_to_remove:
        del cache.cache[key]


def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    hot = [(random.randint(0, n//2), random.randint(n//2, n-1)) for _ in range(hot_pool)]
    queries = []
    
    for _ in range(q):
        if random.random() < p_update:
            idx = random.randint(0, n-1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:
            if random.random() < p_hot:
                left, right = random.choice(hot)
            else:
                left = random.randint(0, n-1)
                right = random.randint(left, n-1)
            queries.append(("Range", left, right))
    
    return queries


def run_benchmark():
    n = 100_000
    q = 50_000
    
    array_no_cache = [random.randint(1, 100) for _ in range(n)]
    array_with_cache = array_no_cache.copy()
    
    queries = make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03)
    
    # Without cache
    start = time.time()
    for query in queries:
        if query[0] == "Range":
            range_sum_no_cache(array_no_cache, query[1], query[2])
        else:
            update_no_cache(array_no_cache, query[1], query[2])
    time_no_cache = time.time() - start
    
    # With cache
    cache.cache.clear()
    start = time.time()
    for query in queries:
        if query[0] == "Range":
            range_sum_with_cache(array_with_cache, query[1], query[2])
        else:
            update_with_cache(array_with_cache, query[1], query[2])
    time_with_cache = time.time() - start
    
    print(f"Без кешу  : {time_no_cache:.2f} с")
    print(f"LRU-кеш   : {time_with_cache:.2f} с (прискорення ×{time_no_cache/time_with_cache:.1f})")


if __name__ == "__main__":
    run_benchmark()