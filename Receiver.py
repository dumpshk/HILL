import socket

key = [[3, 3],
       [2, 5]]

def mod_inverse(a):
    a = a % 26
    for x in range(1, 26):
        if (a * x) % 26 == 1:
            return x
    return -1


def find_inverse():
    a, b = key[0]
    c, d = key[1]

    det = (a*d - b*c) % 26
    det_inv = mod_inverse(det)

    inv = [[0, 0], [0, 0]]

    inv[0][0] = (d * det_inv) % 26
    inv[0][1] = ((-b) * det_inv) % 26
    inv[1][0] = ((-c) * det_inv) % 26
    inv[1][1] = (a * det_inv) % 26

    for i in range(2):
        for j in range(2):
            inv[i][j] %= 26

    return inv


def dec(cipher):
    inv = find_inverse()
    plain = ""

    for i in range(0, len(cipher), 2):
        c1 = ord(cipher[i]) - ord('A')
        c2 = ord(cipher[i+1]) - ord('A')

        p1 = (inv[0][0]*c1 + inv[0][1]*c2) % 26
        p2 = (inv[1][0]*c1 + inv[1][1]*c2) % 26

        plain += chr(p1 + ord('A'))
        plain += chr(p2 + ord('A'))

    return plain

server = socket.socket()
server.bind(("localhost", 9000))
server.listen(1)
conn, addr = server.accept()
cipher = conn.recv(1024).decode()
print("Cipher received:", cipher)
plain = dec(cipher)
if plain.endswith("X"):
    plain = plain[:-1]
print("Plain =", plain)
conn.close()
server.close()