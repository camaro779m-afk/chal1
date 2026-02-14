def snail(matrix):
    if not matrix or not matrix[0]:
        return []
    
    result = []
    n = len(matrix)
    
    top, bottom = 0, n - 1
    left, right = 0, n - 1
    
    while top <= bottom and left <= right:
        
        #  Aller vers la droite
        for i in range(left, right + 1):
            result.append(matrix[top][i])
        top += 1
        
        #  Descendre
        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1
        
        if top <= bottom:
            for i in range(right, left - 1, -1):
                result.append(matrix[bottom][i])
            bottom -= 1
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1
    
    return result
def consecutive_numbers(ch):
    n = len(ch)
    
    for i in range(1, n): 
        first = ch[:i]
        
        # Vérifier zéro en tête
        if first[0] == '0':
            continue
        
        current = int(first)
        temp = first
        count = 1
        
        while len(temp) < n:
            current += 1
            temp += str(current)
            count += 1
        
        if temp == ch and count >= 2:
            return True
    
    return False
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(snail(matrix))

print(consecutive_numbers("99100"))          # True
print(consecutive_numbers("979899100101"))  # True
print(consecutive_numbers("1235"))          # False

