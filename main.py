"""Fast MST solver (Kruskal + union-find) for the make.fun MST Blitz bounty.
Reads the single graph in /input/<id>.in, writes the MST total (or -1) to /output/<id>.out.
Python 3.13, standard library only; exact big-int weights."""
import os


def main():
    name = next(name for name in os.listdir('/input') if name.endswith('.in'))
    with open('/input/' + name, 'rb') as source:
        data = list(map(int, source.read().split()))
    n = data[0]; m = data[1]
    answer = 0
    if n > 1:
        answer = -1
        if m >= n - 1:
            edges = [(data[i + 2], data[i], data[i + 1])
                     for i in range(2, 3*m+2, 3)]
            del data
            edges.sort()
            parent = list(range(n))
            size = [1] * n
            remaining = n - 1
            total = 0
            for weight, u, v in edges:
                while u != parent[u]:
                    parent[u] = parent[parent[u]]
                    u = parent[u]
                while v != parent[v]:
                    parent[v] = parent[parent[v]]
                    v = parent[v]
                if u == v:
                    continue
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                total += weight
                remaining -= 1
                if remaining == 0:
                    answer = total
                    break
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'w') as output:
        output.write(str(answer) + '\n')


if __name__ == '__main__':
    main()
