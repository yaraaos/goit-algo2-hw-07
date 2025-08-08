import random
import time
from functools import lru_cache

# константи
N = 100_000  # довжина масиву
Q = 50_000   # кількість запитів

array = [random.randint(1, 100) for _ in range(N)]

# генерація масиву
def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    hot = [(random.randint(0, n//2), random.randint(n//2, n-1))
           for _ in range(hot_pool)]
    queries = []
    for _ in range(q):
        if random.random() < p_update:        # ~3% запитів — Update
            idx = random.randint(0, n-1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:                                 # ~97% — Range
            if random.random() < p_hot:       # 95% — «гарячі» діапазони
                left, right = random.choice(hot)
            else:                             # 5% — випадкові діапазони
                left = random.randint(0, n-1)
                right = random.randint(left, n-1)
            queries.append(("Range", left, right))
    return queries



# ==== No Cache ====
def range_sum_no_cache(array, left, right):
    return sum(array[left:right + 1])


def update_no_cache(array, index, value):
    array[index] = value


# ==== With LRU Cache ====
@lru_cache(maxsize=1000)
def range_sum_with_cache(left, right):
    return sum(array[left:right + 1])

def update_with_cache(index, value):
    array[index] = value
    range_sum_with_cache.cache_clear()  # Повне очищення кешу після оновлення


# ==== ТЕСТ ====
def main():
    queries = make_queries(N, Q)

    # --- No Cache ---
    global array
    array = [random.randint(1, 100) for _ in range(N)]
    start = time.time()
    for query in queries:
        if query[0] == "Range":
            _, l, r = query
            range_sum_no_cache(array, l, r)
        else:
            _, idx, val = query
            update_no_cache(array, idx, val)
    no_cache_time = time.time() - start

    # --- With LRU Cache ---
    array = [random.randint(1, 100) for _ in range(N)]
    start = time.time()
    for query in queries:
        if query[0] == "Range":
            _, l, r = query
            range_sum_with_cache(l, r)
        else:
            _, idx, val = query
            update_with_cache(idx, val)
    with_cache_time = time.time() - start

    # --- РЕЗУЛЬТАТ ---
    print(f"\nБез кешу  : {no_cache_time:.2f} c")
    print(f"LRU-кеш   : {with_cache_time:.2f} c  (прискорення ×{no_cache_time / with_cache_time:.2f})")
    print(range_sum_with_cache.cache_info())


if __name__ == "__main__":
    main()