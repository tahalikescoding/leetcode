#LC 30444: MOST FREQ PRIME

class Solution:
    def mostFrequentPrime(self, mat: List[List[int]]) -> int:
        m , n = len(mat) , len(mat[0])
        dx = [-1,-1,-1,0,1,1,1,0]
        dy = [-1,0,1,1,1,0,-1,-1]
        freq = {}
        def isprime(num):
            if num<2:
                return False
            for i in range(2,int(num**0.5)+1):
                if num%i == 0 :
                    return False
            return True
        
        for i in range(m):
            for j in range(n): 
                for d in range(8):
                    number = 0 
                    x,y = i,j
                    while 0<=x<m and 0<=y<n:
                        number = number*10 + mat[x][y]
                        if isprime(number) and number>10:
                            freq[number] = freq.get(number,0)+1 
                        x+=dx[d]
                        y+=dy[d]
        if not freq:
            return -1
        maxfreq = max(freq.values())
        return max(num for num,count in freq.items() if count == maxfreq)