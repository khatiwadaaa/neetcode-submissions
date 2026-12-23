class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        mydict={}
        visit=set()
        q=deque()
        
        if endWord not in wordList:
            return 0
        if len(beginWord)==1:
            return 2
        for i in wordList:
            mydict[i]=[]
        for i in range(len(wordList)):
            for k in range(i+1,len(wordList)):
                count=0
                for j in range(len(wordList[i])):
                    if wordList[i][j]==wordList[k][j]:
                        count+=1
                if count==len(wordList[i])-1:
                    mydict[wordList[i]].append(wordList[k])
                    mydict[wordList[k]].append(wordList[i])
        mydict[beginWord]=[]
        for i in range(len(wordList)):
            count=0
            for j in range(len(wordList[i])):
                if wordList[i][j]==beginWord[j]:
                    count+=1
            if count==len(wordList[i])-1:
                mydict[wordList[i]].append(beginWord)
                mydict[beginWord].append(wordList[i])
        total=1
        q.append(beginWord)
        visit.add(beginWord)
        while q:
            levelsize=len(q)
            for j in range(levelsize):
                p=q.popleft()
                if p==endWord:
                    return total
                for i in mydict[p]:
                    if i not in visit:
                        q.append(i)
                        visit.add(i)
            total+=1
        return 0
        
