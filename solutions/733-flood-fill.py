class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        
        a = image[sr][sc]
        
        def fun(x, y):
            if x < 0 or x >= len(image): return
            if y < 0 or y >= len(image[0]): return
            
            if image[x][y] == color: return
            if image[x][y] != a: return
            
            image[x][y] = color
            
            fun(x-1, y)
            fun(x+1, y)
            fun(x, y+1)
            fun(x, y-1)
        
        fun(sr, sc)
        return image
