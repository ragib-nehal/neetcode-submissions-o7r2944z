class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # Involves topological sort, which involves a DAG (Directed Acyclic graph)
        # our goal is to use the list of words to return a string of unique words in 
        # that language, in lexicographically sorted order

        # We can use BFS (Queue) or DFS (Stack)
        # Look for: contradictions, cycles in our constructed graph, we don't want
        # ambiguity 

        # When vising nodes, we want to check if it's already been visited or if it's in 
        # our current path

        adj = { c:set() for w in words for c in w }

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            minLen = min(len(w1), len(w2))
            
            if (len(w1) > len(w2) and w1[:minLen] == w2[:minLen]):
                return ""
            
            for j in range(minLen):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break
        visit = {} # False=visited, True=current path
        res = []

        def dfs(c):
            if c in visit:
                return visit[c]
            
            visit[c] = True

            for nei in adj[c]:
                if dfs(nei):
                    return True

            visit[c] = False
            res.append(c)

        for c in adj:
            if dfs(c):
                return ""
        
        res.reverse()
        return "".join(res)
