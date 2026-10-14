class Solution(object):
    def stringIndices(self, wordsContainer, wordsQuery):
        """
        :type wordsContainer: List[str]
        :type wordsQuery: List[str]
        :rtype: List[int]
        """
        
        Trie = lambda: defaultdict(Trie)
        root = Trie()
    
        def get_better_index(curr_idx, new_idx):
            if curr_idx == -1:
                return new_idx
            if len(wordsContainer[new_idx]) < len(wordsContainer[curr_idx]):
                return new_idx
            if len(wordsContainer[new_idx]) == len(wordsContainer[curr_idx]):
                return min(curr_idx, new_idx)
            return curr_idx

        root_best = -1
        for idx, word in enumerate(wordsContainer):
            node = root
            root_best = get_better_index(root_best, idx)
            
            for char in reversed(word):
                node = node[char]
                node['best_idx'] = get_better_index(node.get('best_idx', -1), idx)
        
        ans = []
        for query in wordsQuery:
            node = root
            last_valid_best = root_best
            
            for char in reversed(query):
                if char in node:
                    node = node[char]
                    last_valid_best = node['best_idx']
                else:
                    break 
                    
            ans.append(last_valid_best)
            
        return ans