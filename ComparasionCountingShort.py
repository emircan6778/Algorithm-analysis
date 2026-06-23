def ComparasionCountingSort(A):
    #input:Array A[1..n] of n orderable integer vlaues
    #output: Array A[1..n] sorted in nondecreasing order
    for i in range(len(A)):
        count=0
        B=[]
    for i in range(len(A)-1):
        for j in range(i+1, len(A)):
            if A[i]<A[j]:
                count[j]+=1
            else:
                count[i]+=1
    for i in range(len(A)):
        B[count[i]]=A[i]
    
    return B