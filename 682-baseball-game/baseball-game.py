class Solution:
    def calPoints(self, operations: list[str]) -> int:
        list1 = []
        for i in range(len(operations)):
            if operations[i] == 'C':
                list1.pop()
            elif operations[i] == 'D':
                list1.append( 2 * int(list1[-1])) 
            elif operations[i] == '+':
                list1.append(int(list1[-1]) + int(list1[-2]))
            else:
                
                list1.append(int(operations[i]))
                
        total = 0         

        for i in range(len(list1)):
            total += int(list1[i])           
        return total