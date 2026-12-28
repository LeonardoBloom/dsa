from collections import deque

def bfs(maze, start, end):
    queue = deque([(start, 0)])
    seen = {start}

    while queue:
        (r, c), dist = queue.popleft()
        if (r, c) == end:
            return dist
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if inside(nr, nc) and maze[nr][nc] != "#" and (nr, nc) not in seen:
                seen.add((nr, nc))
                queue.append()


# queue = deque()
# queue.append(10)
# queue.append(20)
# queue.append(30)
# print(queue)
# print(queue.popleft())
# print(queue)