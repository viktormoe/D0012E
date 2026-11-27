
def sum3(A, n):
    if n < 3:
        return False
    
    if sum3(A, n - 1):
        return True
    
    z = A[n-1]
      
    i = 0
    while i < n - 2:
        j = i + 1

        while j < n - 1:
            x = A[i]
            y = A[j]
            
            if x + y == z or x + z == y or y + z == x:
                return True

            j += 1

        i += 1

    return False
    
    
A = [4, 7, 2, 9, 15]

print(sum3(A, 5))



