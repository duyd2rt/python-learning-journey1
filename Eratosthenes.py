from math import* 
# Do phuc tap : O(N*loglogn) 

# Buoc1 : Coi tat ca cac phan tu la so nguyen to 
prime = [True] * (10**6+1) 

# Buoc 2 : SSang : boi so so nguyen to thi khong phai la so nguen to , ngoai tru chinh no 
# - Duyet i tu 2 ---> sqrt(n)

def sive():
    prime[0],prime[1]=False,False # loai tay chi 0 va 1
    for i in range(2,isqrt(10**6)+1):
        if prime[i] == True :
            for j in range(i*i,10**6+1,i): 
                prime[j]=False 

if __name__=="__main__":
    sive()
    for i in range(100):
        if prime[i]:# O(1)
            print(i,end=' ')
    

    