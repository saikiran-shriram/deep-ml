def trie_operations(words, queries):
    # words: list of strings to insert
    # queries: list of (op, value) tuples where op is 'search' or 'startsWith'
    # return: list of booleans, one per query
    trie = {}

    for word in words:
        node = trie
        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]
        node["$"] = True
    result = []
    for op, value in queries:
        if op == 'search' :
            found = True
            node = trie
            for char in value:
                if char not in node:
                    found =False
                    result.append(False)
                    break
                node = node[char]
            if found :
                result.append("$" in node)
        if op == 'startsWith' :
            found = True
            node = trie
            for char in value:
                if char not in node:
                    found = False
                    break
                node = node[char]
            result.append(found)
    return result



