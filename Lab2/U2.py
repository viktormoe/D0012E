def maxSubArray(array, start, end, top_level = True):
#Varje funktionsanrop tar original arrayen och ett index för start och slut. 
#Detta är för att undvika att behöva skapa nya arrayer för varje anrop. Istället arbetar algoritmen endast med den originella arrayen.
    if start == end:
        if top_level:
            return array[start]
        return (array[start], array[start], array[start], array[start])
    #Base case.

    mid = (start + end) // 2
    left = maxSubArray(array, start, mid, False)
    right = maxSubArray(array, mid + 1, end, False)
    #Divide and conquer rekursionsanrop.

    totalsum = left[0] + right[0]
    #Varje anrop returnerar (totalsum, maxprefix, maxsuffix, maxsum) i en tupel. 
    #Maxprefix är det största värdet av summan av elementen från start till varje position.
    #Maxsuffix är det största värdet av summan av elementan från slutet till varje position.

    if (left[1] > left[0] + right[1]):
    #Om maxprefix i vänster del är större än summan av vänster del och maxprefix i höger del...
        maxprefix = left[1]
        #Då måste maxprefixet av den kombinerade arrayen vara vänster dels maxprefix.
    else:
        maxprefix = left[0] + right[1]
        #Annars är maxprefixet summan av vänster del och maxprefixet i höger del.

    if (right[2] > right[0] + left[2]):
    #Om maxsuffix i höger del är större än summan av höger del och maxsuffix i vänster del...
        maxsuffix = right[2]
        #Då måste maxsuffixet av den kombinerade arrayen vara höger dels maxsuffix.
    else:
        maxsuffix = right[0] + left[2]
        #Annars är maxsuffixet summan av höger del och maxsuffixet i vänster del.

    #Nu måste vi bestämma maxsum för den kombinerade arrayen. Det kan vara maxsum i vänster del, maxsum i höger del eller summan av maxsuffix i vänster del och maxprefix i höger del.
    if ((left[2] + right[1]) > left[3] and (left[2] + right[1]) > right[3]):
    #Om summan av maxsuffix i vänster del och maxprefix i höger del är större än maxsum i vänster del och maxsum i höger del...
        maxsum = left[2] + right[1]
        #Då måste maxsum för den kombinerade arrayen vara summan av maxsuffix i vänster del och maxprefix i höger del.
    elif (left[3] > right[3]):
        #Annars, om maxsum i vänster del är större än maxsum i höger del...
        maxsum = left[3]
        #Då måste maxsum för den kombinerade arrayen vara maxsum i vänster del.
    else:
        maxsum = right[3]
        #Annars måste maxsum för den kombinerade arrayen vara maxsum i höger del.

    if top_level:
        return maxsum
    
    return (totalsum, maxprefix, maxsuffix, maxsum)

A = [-3, 4, 5, 9]

print(maxSubArray(A, 0, 3))
