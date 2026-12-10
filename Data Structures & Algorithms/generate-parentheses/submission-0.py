class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res, path = [], []
        def generate(num_open, num_closed):
            if num_open > num_closed:
                return
            elif num_open == num_closed == 0:
                res.append("".join(path))
            else:
                if num_open > 0:
                    path.append('(')
                    generate(num_open-1, num_closed)
                    path.pop()
                
                path.append(')')
                generate(num_open, num_closed-1)
                path.pop()

        generate(n, n)
        return res

            

        