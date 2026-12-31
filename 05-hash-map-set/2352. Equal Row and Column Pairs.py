class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        row_count={}
       
        for row in grid:
            row_tuple=tuple(row)
            row_count[row_tuple]=row_count.get(row_tuple,0)+1
        count=0
        for col in range(len(grid)):
            column=[]
            for row in range(len(grid)):
                column.append(grid[row] [col])
            column_tuple=tuple(column)
            if column_tuple in row_count:
                count += row_count[column_tuple]
        return count

            
