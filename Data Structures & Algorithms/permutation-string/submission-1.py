class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        myDict = {}
        for s in s1: 
            myDict[s] = myDict.get(s, 0) + 1
        
        l = 0
        for r in range(len(s2)):
            myDict[s2[r]] = myDict.get(s2[r], 0) - 1
            if r - l + 1 > len(s1):
                myDict[s2[l]] += 1
                l += 1
            print(f"Checking {s2[r]} at index {r}")
            print(f"Current window: {l} : {r}")
            print(f"Current dict: {myDict}")
            
            print(f"Number of values in myDict: {len(myDict)}")
            if list(myDict.values()) == [0] * len(myDict):
                return True

        return False






        

        