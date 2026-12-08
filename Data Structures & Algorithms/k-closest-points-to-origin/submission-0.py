import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distance={}
        xo,yo=0,0
        for point in points:
            xi,yi=point
            dist=math.sqrt((xo - xi)**2 + (yo - yi)**2)
            distance[tuple(point)]=dist
        k_elements=list(sorted(distance.items(),key=lambda x:x[1]))[:k]
        ans=[list(key[0]) for key in k_elements if key]
        return ans



        '''
        import math

x1, y1 = 1, 2
x2, y2 = 4, 6

distance = math.sqrt((x1 - x2)**2 + (y1 - y2)**2)
'''


        