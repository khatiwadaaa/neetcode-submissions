class WordDictionary:

    def __init__(self):
        self.hashmap={}        

    def addWord(self, word: str) -> None:
        self.hashmap[word]=word

    def search(self, word: str) -> bool:
        found=False
        if word in self.hashmap:
            return True
        else:
            for i in self.hashmap:
                if found==True:
                    break
                if len(word)!=len(i):
                    continue
                
                for j in range(0,len(word)):
                    if word[j]!="." and word[j]!=i[j]:
                        break
                    else:
                        continue
                if j+1==len(word):
                    if word[j]!="." and word[j]==i[j]:
                        found=True
                    elif word[j]==".":
                        found=True
            if found==True:
                return True
            else:
                return False

            
                
