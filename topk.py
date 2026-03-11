#!/usr/bin/env python3
"""topk — Top-K elements using min-heap. Zero deps."""
import heapq

class TopK:
    def __init__(self, k):
        self.k = k
        self.heap = []

    def add(self, value, key=None):
        item = (key if key is not None else value, value)
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, item)
        elif item[0] > self.heap[0][0]:
            heapq.heapreplace(self.heap, item)

    def get(self):
        return [v for _, v in sorted(self.heap, reverse=True)]

    @property
    def min_value(self):
        return self.heap[0][0] if self.heap else None

def topk_frequent(items, k):
    freq = {}
    for item in items:
        freq[item] = freq.get(item, 0) + 1
    tk = TopK(k)
    for item, count in freq.items():
        tk.add(item, count)
    return [(v, freq[v]) for v in tk.get()]

def topk_stream(stream, k, key=None):
    tk = TopK(k)
    for item in stream:
        tk.add(item, key(item) if key else item)
    return tk.get()

def main():
    import random; random.seed(42)
    # Basic top-k
    data = [random.randint(1, 1000) for _ in range(100)]
    tk = TopK(5)
    for x in data: tk.add(x)
    print(f"Top 5 from 100 random: {tk.get()}")
    print(f"Verify (sorted):       {sorted(data, reverse=True)[:5]}")

    # Most frequent words
    text = "the cat sat on the mat the cat ate the rat the cat sat"
    words = text.split()
    frequent = topk_frequent(words, 3)
    print(f"\nTop 3 frequent words: {frequent}")

    # Top-k by key function
    people = [("Alice",85),("Bob",92),("Carol",78),("Dave",95),("Eve",88)]
    top = topk_stream(people, 3, key=lambda p: p[1])
    print(f"Top 3 scores: {top}")

if __name__ == "__main__":
    main()
