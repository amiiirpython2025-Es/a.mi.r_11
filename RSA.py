import math
import random
def is_prime(number):
    if number<2:
        return False
    i=2
    while i<=int(math.sqrt(number)):
        if number%i==0:
            return False
        i+=1
    return True


def prime_number(start,stop):
    flag=False
    while flag==False:
        p=random.randint(start,stop)
        q=random.randint(start,stop)

        if is_prime(p)==True and is_prime(q)==True and p!=q:
            flag=True
    return p,q

def calc(p,q):
    n=p*q
    phi_n=(p-1)*(q-1)

    if phi_n>65537 and math.gcd(65537,phi_n)==1:
        e=65537
    else:
        e=3
        find=False
        while find==False and e<phi_n:
            if math.gcd(e,phi_n)==1:
                find=True
            else:
                e+=2
    d=pow(e,-1,phi_n)

    return n,phi_n,e,d
def encode(msg,e,n):
    ord_number=[]
    for i in msg:
        message=ord(i)
        text=pow(message,e,n)
        ord_number.append(str(text))
    with open ("pass.txt",mode="w")as file:
        file.write(' '.join(ord_number))

def decode(pass_file,d,n):
    with open(pass_file ,mode="r") as file1:
        chr_txt=file1.read().split()
    
    plain_txt=''
    for num_str in chr_txt:
        chr_str=int(num_str)
        msg=pow(chr_str,d,n)
        plain_txt+= chr(msg)

    with open("msg.txt",mode="w") as f:
        f.write(plain_txt)

eq=True
while eq==True:
    start=int(input("enter a number"))
    stop=int(input("enter a number"))
    if start!=stop:
        eq=False
if start>stop:
    start,stop=stop,start
flag=False

p,q=prime_number(start=start,stop=stop)
print(f"p: {p}")
print(f"q: {q}")

n,phi_n,e,d=calc(p=p,q=q)
print(f"n: {n}")
print(f"phi_n: {phi_n}")
print(f"e: {e}")
print(f"d: {d}")

word=input("enter aq word: ")
encode(word,e,n)

decode(pass_file="pass.txt",d=d,n=n)