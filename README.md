# Mini-Redis (In-Memory Cache Engine)

An in-memory Key-Value store built from scratch in Python implementing **Lazy TTL Expiration**, **Capacity-Bounded LRU Eviction**, live cache telemetry, and an interactive CLI.

## Architecture

    [ Client / CLI Command ]
               │
               ▼
    ┌──────────────────────────────────────────┐
    │         Mini-Redis Engine (RAM)          │
    │  • SET / GET / DEL                       │
    │  • Lazy TTL Expiration on Read           │
    │  • O(1) Ordered-Dict LRU Eviction        │
    │  • Live Telemetry (Hits/Misses/Evictions)│
    └──────────────────────────────────────────┘

## Features
- **Lazy TTL Expiration:** Keys store an `expires_at` timestamp and self-evict on read without background polling overhead.
- **LRU Eviction:** Tracks recency order in RAM; when `MAX_KEYS` is reached, evicts the least recently accessed key.
- **Interactive REPL & Stats:** Live `SET`, `GET`, `DEL`, `STATS`, and `EXIT` commands.

## Benchmark (`benchmark.py`)
Measured locally on Python 3.14 (`MAX_KEYS = 1000`, 10,000 `SET` + 10,000 `GET` operations):

    Completed 20000 operations in 0.0715 seconds
    Throughput: 279705 ops/sec
    STATS -> Hits: 10000 | Misses: 0 | Evictions: 9000 | Hit Rate: 100.0%

## Quickstart
```bash
# Run the interactive CLI
python cache.py

# Run the 20,000-op stress benchmark
python benchmark.py
```