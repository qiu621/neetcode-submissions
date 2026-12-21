
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # words = [beginWord] + wordList

        #
        # for i in range(len(words)):
        #     for j in range(i+1, len(words)):
        #         word_i, word_j = words[i], words[j]
        #         if sum(word_i[k] != word_j[k] for k in range(len(word_i))) == 1:
        #             adj[words[i]].append(words[j])
        #             adj[words[j]].append(words[i])
        patterns = defaultdict(list)
        for word in wordList:
            for i in range(len(word)):
                p = word[:i] + '*' + word[i+1:]
                patterns[p].append(word)


        queue = deque([beginWord])
        visited = set([beginWord])

        length = 1
        while queue:
            for _ in range(len(queue)):
                word = queue.popleft()
                if word == endWord:
                    return length
                
                for i in range(len(word)):
                    p = word[:i] + '*' + word[i+1:]
                    for v in patterns[p]:
                        if v not in visited:
                            visited.add(v)
                            queue.append(v)
            length += 1 
        return 0
        