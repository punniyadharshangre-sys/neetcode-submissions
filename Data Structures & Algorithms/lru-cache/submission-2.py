class LRUCache:
    from collections import OrderedDict

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.hash_map=OrderedDict()
        self.current_capacity=0




    def get(self, key: int) -> int:
        if self.hash_map.get(key,None) is not None:
            self.hash_map.move_to_end(key)
            return self.hash_map[key]
        return -1
    

        

    def put(self, key: int, value: int) -> None:
        if self.hash_map.get(key,None) is not None:
            self.hash_map[key]=value
            self.hash_map.move_to_end(key)
        elif self.capacity>self.current_capacity:
            self.hash_map[key]=value
            self.current_capacity+=1
        else:
            self.hash_map.popitem(last=False)
            self.hash_map[key]=value






        
