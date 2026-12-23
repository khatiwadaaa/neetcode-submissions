class Treenode:
    def __init__(self):
        self.hashmap={}
        self.terminate=False
class PrefixTree:

    def __init__(self):
        self.root=Treenode()
        self.breaked=False
    def insert(self, word: str) -> None:
        temp=self.root
        if word[0] in temp.hashmap:
            temp=temp.hashmap[word[0]]
            for i in range(1,len(word)):
                if word[i] in temp.hashmap:
                    temp=temp.hashmap[word[i]]
                else:
                    self.breaked=True
                    break
            if len(word)!=1 and self.breaked and word[i] not in temp.hashmap:
                temp.hashmap[word[i]]=Treenode()
                temp=temp.hashmap[word[i]]
                for j in range(i+1,len(word)):
                    temp.hashmap[word[j]]=Treenode()
                    temp=temp.hashmap[word[j]]
            temp.terminate=True
        else:
            temp.hashmap[word[0]]=Treenode()
            temp=temp.hashmap[word[0]]
            for j in range(1,len(word)):
                temp.hashmap[word[j]]=Treenode()
                temp=temp.hashmap[word[j]]
            temp.terminate=True

    def search(self, word: str) -> bool:
        temp=self.root
        if word[0] in temp.hashmap:
            temp=temp.hashmap[word[0]]
            for i in range(1,len(word)):
                if word[i] in temp.hashmap:
                    temp=temp.hashmap[word[i]]
                else:
                    return False
            if temp.terminate==True:
                return True
            else:
                return False
        else:
            return False
        
        

    def startsWith(self, prefix: str) -> bool:
        temp=self.root
        if prefix[0] in temp.hashmap:
            temp=temp.hashmap[prefix[0]]
            for i in range(1,len(prefix)):
                if prefix[i] in temp.hashmap:
                    temp=temp.hashmap[prefix[i]]
                else:
                    return False
        else:
            return False
        return True
        