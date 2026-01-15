import time
import hmac
import hashlib
import struct

def generate_totp(email):
    secret = (email + "HENNGECHALLENGE003").encode()
    timestep = 30
    counter = int(time.time() // timestep)

    msg = struct.pack(">Q", counter)
    h = hmac.new(secret, msg, hashlib.sha512).digest()

    offset = h[-1] & 0x0F
    binary = struct.unpack(">I", h[offset:offset+4])[0] & 0x7fffffff
    otp = binary % (10 ** 10)

    return str(otp).zfill(10)

email = "adiprd17@gmail.com"
print(generate_totp(email))
