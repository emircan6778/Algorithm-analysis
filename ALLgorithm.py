import math 

def MinDistance(A):
    dmin=math.inf 
    n=len(A)
    for i in range(n-1):
        for j in range(i+1, n):
            if i!=j and abs(A[i]-A[j])<dmin:
                dmin=abs(A[i]-A[j])
    return dmin
 
#-----------------------------------------------------------------------------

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
#-----------------------------------------------------------------------------
def search(A, x):
    B=ComparasionCountingSort(A)
    C=binary_search(B, x)
    return C
#-----------------------------------------------------------------------------

def max(A):
    B=ComparasionCountingSort(A)
    return B[-1]
#------------------
# -----------------------------------------------------------
def min(A):
    B=ComparasionCountingSort(A)
    return B[0]
#----------------------------------------------------------------------------
def range(A):
    B=ComparasionCountingSort(A)
    return B[-1]-B[0]
#----------------------------------------------------------------------------
def sequential_search(A, x):
    #Her elemana bakar ve x elemanını bulursa indexini döndürür. Bulamazsa -1 döndürür. 
    for i in range(len(A)):
        if A[i] == x:
            return i
    return -1
#-----------------------------------------------------------------------------------
def binary_search(A, x):
    #A dizisinin sıralı olduğunu varsayar. x elemanını bulursa indexini döndürür. Bulamazsa -1 döndürür.
    low = 0
    high = len(A) - 1
    while low <=high:
        mid = (low+high)//2
        if A[mid] == x:
            return mid
        elif A[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
    return -1
#-----------------------------------------------------------------------------------
def interpolation_search(A, x):
    #A dizisinin sıralı olduğunu varsayar. x elemanını bulursa indexini döndürür. Bulamazsa -1 döndürür.
    low = 0
    high = len(A) - 1
    while low <= high and x >= A[low] and x <= A[high]:
        pos = low + ((high - low) // (A[high] - A[low]) * (x - A[low]))
        if A[pos] == x:
            return pos
        elif A[pos] < x:
            low = pos + 1
        else:
            high = pos - 1
    return -1
#-----------------------------------------------------------------------------------
def mod(A):
    repat = {}
    for i in A:
        if i in repat:
            repat[i] += 1
        else:
            repat[i] = 1

    max_count = max(repat.values())   

    for eleman, sayi in repat.items():
        if sayi == max_count:
            return eleman             
#-----------------------------------------------------------------------------------
def medyan (A):
    B=ComparasionCountingSort(A)
    n=len(B)
    if n%2==0:
        a=(B[n//2-1]+B[n//2])/2
        return a
    else:
        return B[n//2]
#-----------------------------------------------------------------------------------

def UniqueElements(A):
 n=len(A)
 for i in range(n-1):
     for j in range(i+1, n):
            if A[i]==A[j]:
                return False
 return True
#-----------------------------------------------------------------------------------


