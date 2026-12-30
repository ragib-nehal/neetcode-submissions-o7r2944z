class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # Involves topological sort, which involves a DAG (Directed Acyclic graph)
        # our goal is to use the list of words to return a string of unique words in 
        # that language, in lexicographically sorted order

        # We can use BFS (Queue) or DFS (Stack) 
        # Look for: contradictions, cycles in our constructed graph, we don't want
        # ambiguity, if we have ambiguity we just return the empty string ("")

        # When vising nodes, we want to check if it's already been visited or if it's in 
        # our current path

        # we will use post-order DFS, then reverse the string 
        # this is topological sort, we're building the result in reverse order

        # Two things we need to track: 
        # Has a node been visited (vist)
        # if a node is in our current path (Path)
        # use a dict to keep track of visited nodes

        adj = { c:set() for w in words for c in w }

        # Lets go through all the word pairs
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            minLen = min(len(w1), len(w2))
            
            if (len(w1) > len(w2) and w1[:minLen] == w2[:minLen]): # invalid ordering 
                return ""
            
            for j in range(minLen):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break
        visit = {} # False=visited, True=current path
        res = [] # result string

        def dfs(c):
            if c in visit:
                return visit[c]
            
            visit[c] = True

            for nei in adj[c]:
                if dfs(nei):
                    return True # detects a loop

            visit[c] = False
            res.append(c)

        for c in adj:
            if dfs(c):
                return ""
        
        res.reverse() # reverse the result
        return "".join(res)
