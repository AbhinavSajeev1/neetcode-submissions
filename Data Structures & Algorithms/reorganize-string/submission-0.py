class Solution:
    def reorganizeString(self, s: str) -> str:
        hashmap = {}
        for char in s:
            hashmap[char] = hashmap.get(char, 0) + 1
        maxHeap = [[count, char] for char, count in hashmap.items()]
        heapq.heapify_max(maxHeap)

        newStr = []
        prev = None

        while maxHeap or prev:
            if prev and not maxHeap:
                return ""
            count, value = heapq.heappop_max(maxHeap) 
            newStr.append(value)
            count -= 1

            if prev:
                heapq.heappush_max(maxHeap, prev)
                prev = None
            
            if count > 0:
                prev = [count, value]
        return "".join(newStr)
