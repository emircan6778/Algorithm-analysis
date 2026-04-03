
#Sayıları Küçükten büyüğe sıralayan algoritma 

n = int(input("Dizi kaç elemanlı olsun: "))

b = []
for i in range(n):
    a = int(input(f"Dizinin {i+1}. elemanını giriniz: "))
    b.append(a)

count = [0]*n
s = [0]*n

for i in range(n-1):
    for j in range(i+1, n):
        if b[i] < b[j]:
            count[j] = count[j] + 1
        else:
            count[i] = count[i] + 1

for i in range(n):
    s[count[i]] = b[i]

print("Sıralı dizi:", s)
    
    