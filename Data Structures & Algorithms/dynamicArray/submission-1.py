class DynamicArray:
    
    def __init__(self, capacity: int):
        self.arr = []
        self.capacity = capacity

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        self.arr.append(n)

        if self.getSize() > self.getCapacity():
            self.resize()

    def popback(self) -> int:
        return self.arr.pop()

    def resize(self) -> None:
        self.capacity *= 2

    def getSize(self) -> int:
        return len(self.arr)
    
    def getCapacity(self) -> int:
        return self.capacity