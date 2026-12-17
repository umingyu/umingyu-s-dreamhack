from pwn import *

context.log_level = 'debug'

r = remote('HOST', PORT)
for i in range(50) :
    first_num = int(r.recvuntil(b'+', drop=True))
    second_num = int(r.recvuntil(b'=?\n', drop=True))

    result = first_num+second_num

    r.sendline(str(result).encode())
    
r.interactive()

