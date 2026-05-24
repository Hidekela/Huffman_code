def HuffmanCode(A, P, d):
    k = len(A)
    assert k == len(P)
    if k == 1: return [[],[]]
    m = k % (d - 1)
    if d == 2: s = 2
    if d > 2: s = m if 2 <= m <= d - 2 else m + d - 1 # if m == 0 or 1
    q = sum(P[k - s : k])
    P_ = P[:k - s] + [q]
    A_ = A[:k - s] + ["a"+str(k)] # yes, a* is non-sense in the algorithm
    P_, A_ = parallelSort(P_, A_) # p1 >= p2 >= ... >= pk
    T_ = HuffmanCode(A_, P_, d)
    T = [[],[]]
    T[1] = T_[1] + [("a"+str(k), a_) for a_ in A[k - s:]]
    T[0] = T_[0] + A[k - s:] # averina ilay nesorina
    return T

def treeToCodeTable(T):
    # T[1][0][0] = a_k no root, atao micorrespondre @ tsy misy
    old_vertice_0 = ""
    codeTable = [""]
    charTable = [T[1][0][0]]
    k = 0
    # vertice_change = False
    for edge in T[1]:
        if old_vertice_0 == edge[0]:
            # vertice_change = False
            k += 1
        elif old_vertice_0 == "":
            # vertice_change = True
            old_vertice_0 = edge[0]
        else:
            # vertice_change = True
            old_vertice_0 = edge[0]
            k = 0
        # tsy ampidirina raha tsy vaovao
        if edge[0] in charTable:
            prefix = codeTable[charTable.index(edge[0])]
            codeTable.append(prefix + str(k))
            charTable.append(edge[1])
        # else:
        #     codeTable.append(str(k))
        #     charTable.append(edge[1])
        # if len(edge[1]) == 1: # satria 'ak' ilay tsy izy
        #     codeTable.append(str(k)) # satria mety hisy "01"
        #     charTable.append(edge[1])
        # esorina ilay 'ak' tsy misy ilaina azy ireny
    for i in range(len(charTable) - 1, -1, -1):
        if len(charTable[i]) != 1:
            charTable.pop(i)
            codeTable.pop(i)
    return codeTable, charTable

def encode(message, codeTable, charTable):
    assert len(codeTable) > 0 and len(codeTable) == len(charTable)
    assert len(codeTable[0]) > 0

    encodedMessage = ""
    lenBloc = len(charTable[0])
    lenDecodedMessage = len(message)
    assert lenDecodedMessage == (lenDecodedMessage // lenBloc) * lenBloc

    for i in range(lenDecodedMessage // lenBloc):
        bloc = ""
        for j in range(lenBloc):
            bloc += message[lenBloc*i + j]
        encodedMessage += codeTable[charTable.index(bloc)]

    return encodedMessage

# def decode(codedMessage, codeTable, charTable):
#     assert len(codeTable) > 0 and len(codeTable) == len(charTable)
#     assert len(codeTable[0]) > 0

#     decodedMessage = ""
#     lenBloc = len(codeTable[0])
#     lenCodedMessage = len(codedMessage)
#     assert lenCodedMessage == (lenCodedMessage // lenBloc) * lenBloc

#     for i in range(lenCodedMessage // lenBloc):
#         bloc = ""
#         for j in range(lenBloc):
#             bloc += codedMessage[lenBloc*i + j]
#         decodedMessage += charTable[codeTable.index(bloc)]

#     return decodedMessage

def getInputAlphabetProbability(text):
    char_list = list(set(text))
    probabilities = [text.count(char) / len(text) for char in char_list]
    probabilities, char_list = parallelSort(probabilities, char_list)
    return char_list, probabilities

def parallelSort(principal_list, second_list):
    assert len(principal_list) == len(second_list)
    for i in range(len(principal_list) - 1):
        for j in range(i + 1, len(principal_list)):
            if principal_list[i] < principal_list[j]: # decreasing
                principal_list[i], principal_list[j] = principal_list[j], principal_list[i]
                second_list[i], second_list[j] = second_list[j], second_list[i]
    return principal_list, second_list

if __name__ == "__main__":
    print("Huffman code")
    print("\n")
    text = input("Enter a text to encode: ")
    d = int(input("Enter d (for d-ary code): "))
    A, P = getInputAlphabetProbability(text)
    T = HuffmanCode(A, P, d)
    print("Tree:", T)
    codeTable, charTable = treeToCodeTable(T)
    print("Code table:", codeTable)
    print("Char table:", charTable)
    print("Encoding...")
    encodedText = encode(text, codeTable, charTable)
    print("Encoded text:", encodedText)
    # print("Decoding...")
    # decodedText = decode(encodedText, codeTable, charTable)
    # print("Decoded text:", decodedText)
