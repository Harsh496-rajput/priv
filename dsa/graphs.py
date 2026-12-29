"""Graph practice, questions 131–134, 137–139, 142–145."""
from collections import deque
import heapq
import unittest


def bfs(graph, start):
    """Reachable vertices in BFS order. O(V+E) time/O(V) space."""
    seen, queue, order = {start}, deque([start]), []
    while queue:
        v = queue.popleft()
        order.append(v)
        for w in graph.get(v, ()):
            if w not in seen:
                seen.add(w)
                queue.append(w)
    return order


def dfs(graph, start):
    """Reachable vertices in DFS order. O(V+E) time/O(V+E) stack space."""
    seen, stack, order = set(), [start], []
    while stack:
        v = stack.pop()
        if v not in seen:
            seen.add(v)
            order.append(v)
            stack.extend(reversed(graph.get(v, ())))
    return order


def connected_components(graph):
    """Count components of an undirected adjacency list. O(V+E)/O(V)."""
    vertices = set(graph) | {v for links in graph.values() for v in links}
    seen, count = set(), 0
    for v in vertices:
        if v not in seen:
            seen.update(bfs(graph,v))
            count += 1
    return count


def number_of_islands(grid):
    """Count 4-neighbor islands in rectangular 0/1 grid. O(rows*cols) time/space."""
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    if any(len(row)!=cols for row in grid):
        raise ValueError('Expected rectangular grid')
    seen, islands = set(), 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c]!=1 or (r,c) in seen:
                continue
            islands += 1
            seen.add((r,c))
            queue = deque([(r,c)])
            while queue:
                x,y = queue.popleft()
                for a,b in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
                    if 0<=a<rows and 0<=b<cols and grid[a][b]==1 and (a,b) not in seen:
                        seen.add((a,b)); queue.append((a,b))
    return islands


def undirected_cycle(graph):
    """Detect a cycle in simple undirected adjacency list. O(V+E) time/O(V) space."""
    seen, missing = set(), object()
    for root in graph:
        if root in seen:
            continue
        seen.add(root)
        queue = deque([(root,missing)])
        while queue:
            v,parent = queue.popleft()
            for w in graph.get(v,()):
                if w not in seen:
                    seen.add(w); queue.append((w,v))
                elif w!=parent:
                    return True
    return False


def topological_sort(graph):
    """Kahn's algorithm. Return ordering or raise ValueError on cycles. O(V+E)/O(V)."""
    indegree = dict.fromkeys(graph,0)
    for links in graph.values():
        for w in links:
            indegree[w] = indegree.get(w,0)+1
    queue = deque(v for v,d in indegree.items() if d==0)
    order = []
    while queue:
        v = queue.popleft(); order.append(v)
        for w in graph.get(v,()):
            indegree[w]-=1
            if indegree[w]==0:
                queue.append(w)
    if len(order)!=len(indegree):
        raise ValueError('Graph has a cycle')
    return order


def directed_cycle(graph):
    """Detect a directed cycle via topological sorting. O(V+E)/O(V)."""
    try:
        topological_sort(graph)
        return False
    except ValueError:
        return True


def is_bipartite(graph):
    """Two-color an undirected graph, including disconnected components. O(V+E)/O(V)."""
    colors = {}
    for root in graph:
        if root in colors:
            continue
        colors[root] = 0
        queue = deque([root])
        while queue:
            v = queue.popleft()
            for w in graph.get(v,()):
                if w in colors:
                    if colors[w]==colors[v]:
                        return False
                else:
                    colors[w] = 1-colors[v]; queue.append(w)
    return True


def unweighted_distances(graph, start):
    """Shortest distances from start, omitting unreachable vertices. O(V+E)/O(V)."""
    distances, queue = {start:0},deque([start])
    while queue:
        v=queue.popleft()
        for w in graph.get(v,()):
            if w not in distances:
                distances[w]=distances[v]+1; queue.append(w)
    return distances


def dijkstra(graph, start):
    """Weighted adjacency {v:[(w,cost)]}; reject negative costs. O((V+E)log(E+1)) time/O(V+E) space."""
    if any(cost<0 for links in graph.values() for _,cost in links):
        raise ValueError('Dijkstra requires nonnegative weights')
    distances, heap, sequence = {start:0},[(0,0,start)],0
    while heap:
        dist,_,v=heapq.heappop(heap)
        if dist!=distances[v]:
            continue
        for w,cost in graph.get(v,()):
            next_dist=dist+cost
            if next_dist<distances.get(w,float('inf')):
                distances[w]=next_dist
                sequence+=1; heapq.heappush(heap,(next_dist,sequence,w))
    return distances


def bellman_ford(vertices, edges, start):
    """Return reachable distances, raise on reachable negative cycle. O(V*E) time/O(V) space."""
    vertices=list(vertices)
    edges=list(edges)
    dist={v:float('inf') for v in vertices}
    if start not in dist or any(a not in dist or b not in dist for a,b,_ in edges):
        raise ValueError('Unknown vertex')
    dist[start]=0
    for _ in range(len(vertices)-1):
        changed=False
        for a,b,w in edges:
            if dist[a]+w<dist[b]:
                dist[b]=dist[a]+w; changed=True
        if not changed:
            break
    if any(dist[a]+w<dist[b] for a,b,w in edges):
        raise ValueError('Reachable negative cycle')
    return {v:d for v,d in dist.items() if d!=float('inf')}


class GraphTests(unittest.TestCase):
    def test_traversal(self):
        g={0:[1,2],1:[3],2:[3],3:[]}
        self.assertEqual(bfs(g,0),[0,1,2,3])
        self.assertEqual(dfs(g,0),[0,1,3,2])
        self.assertEqual(bfs({},0),[0])

    def test_components(self):
        self.assertEqual(connected_components({0:[1],1:[0],2:[]}),2)
        self.assertEqual(connected_components({}),0)

    def test_islands(self):
        self.assertEqual(number_of_islands([[1,0,1],[1,0,0]]),2)
        self.assertEqual(number_of_islands([]),0)

    def test_island_grid_shape(self):
        self.assertEqual(number_of_islands([[], []]), 0)
        for grid in ([[], [1]], [[1], []], [[0, 1], [1]]):
            with self.subTest(grid=grid), self.assertRaises(ValueError):
                number_of_islands(grid)

    def test_undirected_cycle(self):
        self.assertFalse(undirected_cycle({0:[1],1:[0,2],2:[1]}))
        self.assertTrue(undirected_cycle({0:[1,2],1:[0,2],2:[0,1]}))

    def test_topological(self):
        order=topological_sort({0:[1,2],1:[2]})
        self.assertEqual(order,[0,1,2])
        self.assertTrue(directed_cycle({0:[1],1:[0]}))
        self.assertFalse(directed_cycle({0:[1]}))
        with self.assertRaises(ValueError):
            topological_sort({0:[0]})

    def test_bipartite(self):
        self.assertTrue(is_bipartite({0:[1],1:[0],2:[]}))
        self.assertFalse(is_bipartite({0:[1,2],1:[0,2],2:[0,1]}))

    def test_unweighted(self):
        self.assertEqual(unweighted_distances({0:[1,2],1:[2],2:[],3:[]},0),{0:0,1:1,2:1})

    def test_dijkstra(self):
        self.assertEqual(dijkstra({0:[(1,9),(2,1)],2:[(1,2)]},0),{0:0,2:1,1:3})
        with self.assertRaises(ValueError):
            dijkstra({0:[(1,-1)]},0)

    def test_bellman(self):
        self.assertEqual(bellman_ford([0,1,2],[(0,1,4),(1,2,-3)],0),{0:0,1:4,2:1})
        with self.assertRaises(ValueError):
            bellman_ford([0,1],[(0,1,1),(1,0,-2)],0)


if __name__ == '__main__':
    unittest.main()
