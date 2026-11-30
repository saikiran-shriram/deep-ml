def detect_cycles(ll_next, graph):
    # ll_next: list of next-node indices, -1 means null, start at node 0
    # graph: adjacency list of a directed graph
    # return (entry_index_or_-1, graph_has_cycle_bool)
    entry = -1
    slow = 0
    fast = 0
    if ll_next:
        while fast != -1 and ll_next[fast]  != -1 :
            slow = ll_next[slow]
            fast = ll_next[ll_next[fast]]
            if slow == fast :
                break
        if slow == fast and fast != -1:
            slow = 0
            while slow != fast :
                slow = ll_next[slow]
                fast = ll_next[fast]
            entry = slow
    visited = [0] * len(graph)
    cycle = False
    def dfs(node):
        if visited[node] == 1:
            return True
        if visited[node] == 2:
            return False
        visited[node] = 1
        for neighbour in graph[node]:
            if dfs(neighbour):
                return True
        visited[node] = 2
        return False
    for node in range(len(graph)):
        if visited[node] == 0:
            if dfs(node):
                cycle = True
                break
    return (entry,cycle)


