class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:

        q = deque(students)

        while sandwiches[0] in q and sandwiches:
            if(sandwiches[0] == q[0]):
                q.popleft()
                sandwiches.pop(0)
                if(sandwiches == []):
                    break
            else:
                studentToMoveBack = q[0]
                q.popleft()
                q.append(studentToMoveBack)    
        
        return len(sandwiches)