a=int(input("Lütfen EBOB(A,B) olacak şekilde bir A sayısı giriniz:"))
b=int(input("Lütfen EBOB(A,B) olacak şekilde bir B sayısı giriniz:"))
if b>a:
    t=a
    a=b
    b=a
while b!=0:
    r=a%b
    a=b
    b=r
    
print(f"Girilen sayıların ebobu {a}")