#!/usr/bin/env python3
"""Top-K elements finder using min-heap. Works on files, stdin, or JSON."""
import sys, heapq, json

def topk_numbers(data, k, reverse=False):
    if reverse: return heapq.nsmallest(k, data)
    return heapq.nlargest(k, data)

def topk_lines(lines, k, key=None, reverse=False):
    if key == 'length': keyfn = len
    elif key == 'words': keyfn = lambda l: len(l.split())
    else: keyfn = lambda l: l
    items = sorted(lines, key=keyfn, reverse=not reverse)
    return items[:k]

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser(description='Find top-K elements')
    p.add_argument('k', type=int, help='Number of elements')
    p.add_argument('file', nargs='?', default='-')
    p.add_argument('--numeric', '-n', action='store_true')
    p.add_argument('--key', choices=['length', 'words'], default=None)
    p.add_argument('--bottom', action='store_true', help='Bottom K instead')
    p.add_argument('--json', action='store_true')
    args = p.parse_args()
    text = sys.stdin.read() if args.file == '-' else open(args.file).read()
    lines = [l for l in text.strip().split('\n') if l]
    if args.numeric:
        nums = [float(l) for l in lines]
        result = topk_numbers(nums, args.k, args.bottom)
        for v in result: print(v)
    else:
        result = topk_lines(lines, args.k, args.key, args.bottom)
        if args.json: print(json.dumps(result, indent=2))
        else:
            for l in result: print(l)
