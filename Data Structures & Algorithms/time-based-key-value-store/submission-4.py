class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        """
        stores the key value pair at a given timestamp
        """
        # i could store timestampt, value, in a touple
        # set will always be put in strictly increasing order
        if(self.store.get(key) == None):
            self.store[key] = [(timestamp, value)]
        else:
            self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        """
        return value that matches with key, and happend most recently past the given time
        so like if an object was made at timestamp 3, and we pass timestampt two, it will
        return nothing, but timestamp 4 will return the object at timestamp 3.
        """
        
        history = self.store.get(key, [])
        l, r = 0, len(history) - 1
        mostRecent = ""
        while(l <= r):
            mid = (l + r) // 2
            if(history[mid][0] == timestamp):
                return history[mid][1]
            # if the timestamp in mid is greater than timestamp, we need to go left
            elif(history[mid][0] > timestamp):
                r = mid - 1
            # the mid timestamp is less than timestamp, we store it and go right
            else:
                mostRecent = history[mid][1]
                l = mid + 1
           
        return mostRecent

