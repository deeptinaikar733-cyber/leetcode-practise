class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        ans=[]
        def solve(cur,open,close):
            if len(cur)==2*n:
                ans.append(cur)
                return 
            if open<n:
                solve(cur+"(",open+1,close)
            if close<open:
                solve(cur+")",open,close+1)
        solve("",0,0)
        return ans
            
        