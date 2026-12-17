from pwn import *

context.log_level = "debug"

r = remote('HOST', PORT)
dummy = r.recvuntil("There are 50 rounds.")
r.recvline()
for rounds in range(50) :
    r.recvline()
    while 1 :
        num = str(r.recvline())
        if num.split(". ")[1] != "flag\\n'" :
            continue
        else : 
            num1 = num.split(". ")[0] 
            break
    dummy = r.recvuntil(b"Which item do you want to buy?", drop = True);
    r.recvline()
    num2 = num1.split("'")[1]
    r.sendline(num2.encode())

r.interactive()
    

