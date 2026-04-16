import socket

key = [[3, 3],
       [2, 5]]

def enc(text):
    text = text.upper().replace(" ", "")
    if len(text) % 2 != 0:
        text += "X"

    cipher = ""

    for i in range(0, len(text), 2):
        p1 = ord(text[i]) - ord('A')
        p2 = ord(text[i+1]) - ord('A')

        c1 = (key[0][0]*p1 + key[0][1]*p2) % 26
        c2 = (key[1][0]*p1 + key[1][1]*p2) % 26

        cipher += chr(c1 + ord('A'))
        cipher += chr(c2 + ord('A'))

    return cipher
s = socket.socket()
s.connect(("localhost", 9000))
plain = input("Enter message: ")
cipher = enc(plain)
print("Cipher =", cipher)
s.send(cipher.encode())
s.close()