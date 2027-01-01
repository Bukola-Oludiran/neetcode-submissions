class Solution:
    from collections import deque
    def leastInterval(self, tasks: List[str], n: int) -> int:

        frequencyList = {}

        for task in tasks:
            if task in frequencyList:
                frequencyList[task] += 1

            else:
                frequencyList[task] = 1
        
        queue = deque([])
        MaxHeap = []
        time = 0
        for item in frequencyList:
            heapq.heappush(MaxHeap, (-(frequencyList[item]), item))

        

        while MaxHeap or queue:
            freq, item = heapq.heappop(MaxHeap)
            freq = -freq - 1

            time += 1
            if freq > 0:
                validAfter = time + n
                queue.appendleft((freq, item, validAfter))
            

            if len(queue) > 0:
                freq, item, validAfter = queue[-1]
                if time == validAfter:
                    queue.pop()
                    heapq.heappush(MaxHeap, (-freq, item))
            
            if len(MaxHeap) == 0:
                if len(queue) > 0:
                    freq, item, validAfter = queue[-1]
                    time = validAfter
                    queue.pop()
                    heapq.heappush(MaxHeap, (-freq, item))


        return time



            



            




                
                    
        
            
