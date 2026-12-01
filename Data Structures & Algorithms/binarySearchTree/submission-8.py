from sortedcontainers import SortedDict
class TreeMap:
    
    def __init__(self):
        self.treeMap = SortedDict()

    def insert(self, key: int, val: int) -> None:
        self.treeMap[key] = val

    def get(self, key: int) -> int:
        return self.treeMap.get(key,-1)

    def getMin(self) -> int:
        if len(self.treeMap) < 1:
            return -1
        keys = self.treeMap.keys()
        return self.treeMap[keys[0]]

    def getMax(self) -> int:
        if len(self.treeMap) < 1:
            return -1
        keys = self.treeMap.keys()
        return self.treeMap[keys[-1]]

    def remove(self, key: int) -> None:
        if key in self.treeMap:
            del self.treeMap[key]

    def getInorderKeys(self) -> List[int]:
        keys = self.treeMap.keys()
        return list(keys)
