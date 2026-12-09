import time
store ={}
MAX_KEYS=3
stats ={"hits":0,"misses":0,"evictions":0}
def set_key(key,value,ttl=10,quiet=False):
    if key in store:
       del store[key]
    elif len(store)>=MAX_KEYS:
       oldest = list(store.keys())[0]
       del store[oldest]
       stats["evictions"]+=1
       if not quiet:
        print(f"EVICTED {oldest}")
    
    store[key] = {
    "value": value,
    "expires_at": time.time() + ttl
}   
    if not quiet:
     print(f"SET {key} -> {value}")

def get_key(key):
    if key in store:
    
     if time.time()>store[key]["expires_at"]:
        del store[key]
        stats["misses"]+=1
        return "key expired"
     data = store.pop(key)
     store[key] = data
     stats["hits"]+=1
     return data["value"]
    stats["misses"] += 1
    return "key not found"
def delete_key(key):
   if key in store:
    del store[key]
    return f"Deleted {key}"
   return "key not found"
def show_stats():
    total = stats["hits"] + stats["misses"]
    if total > 0:
        hit_rate = (stats["hits"] / total) * 100
    else:
        hit_rate = 0
    print(f"STATS -> Hits: {stats['hits']} | Misses: {stats['misses']} | Evictions: {stats['evictions']} | Hit Rate: {hit_rate:.1f}%")
if __name__ == "__main__":
    print("Mini-Redis Ready! Commands: SET <key> <val> [ttl] | GET <key> | DEL <key> | STATS | EXIT")

    while True:
        raw = input("mini-redis> ").strip()
        if not raw:
            continue

        parts = raw.split()
        cmd = parts[0].upper()

        if cmd == "EXIT":
            break
        elif cmd == "SET":
            key = parts[1]
            value = parts[2]
            if len(parts) > 3:
                ttl = int(parts[3])
            else:
                ttl = 10
            set_key(key, value, ttl)
        elif cmd == "GET":
            print(get_key(parts[1]))
        elif cmd == "DEL":
            print(delete_key(parts[1]))
        elif cmd == "STATS":
            show_stats()
        else:
            print("Unknown command")