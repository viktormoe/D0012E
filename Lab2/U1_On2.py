def sum2(A, n):
    if n <= 1:
        return False

    if n == 2:
        if A[0] > A[1]:
            A[0], A[1] = A[1], A[0]
        return False

    if sum2(A, n - 1):
        return True

    z = A[n - 1]

    # Kontrollera om två gamla tal summerar till z
    left = 0
    right = n - 2

    while left < right:
        summa = A[left] + A[right]

        if summa == z:
            return True
        elif summa < z:
            left += 1
        else:
            right -= 1

    # Kontrollera om z + ett gammalt tal = ett annat
    target = z if z >= 0 else -z

    i = 0
    j = 1

    while j < n - 1:
        skillnad = A[j] - A[i]

        if skillnad == target:
            return True
        elif skillnad < target:
            j += 1
        else:
            i += 1
            if i == j:
                j += 1

    # Sätt in z på rätt plats i den sorterade delen
    i = n - 2

    while i >= 0 and A[i] > z:
        A[i + 1] = A[i]
        i -= 1

    A[i + 1] = z

    return False


A = [2, 4, 7, 9, 15]
print(sum2(A, 5))