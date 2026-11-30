class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        l = 0
        while l < len(students) and students:
            if students[0] == sandwiches[0]:
                students.pop(0)
                sandwiches.pop(0)
                l=0
            else:
                students.append(students.pop(0))
                l=l+1


                
        return len(students)
