class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        # course schedule
        # looping for loops in direcrted graph

        course = {i : [] for i in range(numCourses)}

        for crs, prq in prerequisites:
            course[crs].append(prq)
        
        # need dfs to look through all courses
        # want to see if we have seen this course yet for loop
        visited = set()

        def dfs(c):
            if c in visited:
                return False
            # if can be finished
            if course[c] == []:
                return True
            
            # now we have visited
            visited.add(c)
            
            for p in course[c]:
                # if the course has already been seen return false
                if not dfs(p):
                    return False
            
            # back tracking now
            visited.remove(c)
            # all courses seen and good so make list empty
            course[c] = []

            return True


        for g in range(numCourses):
            if not dfs(g):
                return False
        
        return True
        


        