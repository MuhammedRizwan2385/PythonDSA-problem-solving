'''

Code
Testcase
Testcase
Test Result
64. Minimum Path Sum
Solved
Medium
Topics
premium lock icon
Companies
Given a m x n grid filled with non-negative numbers, find a path from top left to bottom right, which minimizes the sum of all numbers along its path.

Note: You can only move either down or right at any point in time.

 

Example 1:


Input: grid = [[1,3,1],[1,5,1],[4,2,1]]
Output: 7
Explanation: Because the path 1 → 3 → 1 → 1 → 1 minimizes the sum.
Example 2:

Input: grid = [[1,2,3],[4,5,6]]
Output: 12
 

Constraints:

m == grid.length
n == grid[i].length
1 <= m, n <= 200
0 <= grid[i][j] <= 200

'''


class Solution(object):
    def minPathSum(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m=len(grid)
        n=len(grid[0])
        dp=[[-1]*n for _ in range(m)]
        
      
        for i in range(m):
            for j in range(n):
                  from_left,from_up=None,None
                  if j!=0:from_left=dp[i][j-1]
                  if i!=0:from_up=dp[i-1][j]
                  
                  if from_left!=None and from_up !=None:dp[i][j]=grid[i][j]+min(from_left,from_up)
                  elif from_left!=None:dp[i][j]=grid[i][j]+dp[i][j-1]
                  elif from_up!=None :dp[i][j]=grid[i][j]+dp[i-1][j]
                  else:dp[i][j]=grid[i][j]
        return dp[m-1][n-1]


        
