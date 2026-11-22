class DynamicArray:
    
    def __init__(self, capacity: int):
        self.array = [0] * capacity
        self.size = 0

    def get(self, i: int) -> int:
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        self.array[i] = n

    def pushback(self, n: int) -> None:
        if self.size == len(self.array):
            self.resize()
        self.array[self.size] = n
        self.size += 1

    def popback(self) -> int:
        value = self.array[self.size - 1]
        self.array[self.size - 1] = 0
        self.size -= 1
        return value
 

    def resize(self) -> None:
        updated_capacity = 2 * len(self.array)
        array = [0] * updated_capacity
        for i in range(len(self.array)):
            array[i] = self.array[i]
        self.array = array


    def getSize(self) -> int:
        return self.size
        
    
    def getCapacity(self) -> int:
        return len(self.array)
