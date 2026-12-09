import time
import cache

cache.MAX_KEYS = 1000  # Hold up to 1,000 keys during stress test
TOTAL_OPS = 10000

start = time.time()

for i in range(TOTAL_OPS):
    cache.set_key(f"key_{i}", f"val_{i}", ttl=60, quiet=True)
    cache.get_key(f"key_{i}")

elapsed = time.time() - start
total_requests = TOTAL_OPS * 2  # 10,000 SETs + 10,000 GETs
ops_per_sec = total_requests / elapsed

print(f"Completed {total_requests} operations in {elapsed:.4f} seconds")
print(f"Throughput: {int(ops_per_sec)} ops/sec")
cache.show_stats()