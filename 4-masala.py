def count_ones(matrix):
    result = []
    
    for row in matrix:
        result.append(row.count(1))
    
    return result

matrix = [[1, 0, 1], [1, 1, 0], [0, 0, 1]]
print(count_ones(matrix))