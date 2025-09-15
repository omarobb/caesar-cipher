import art

caesar=art.logo
print(caesar)

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


def decrypt(original_text,shift_amount):

    word = ""
    for lettar in original_text:
        shift_lett = alphabet[alphabet.index(lettar) - shift_amount]
        word += shift_lett

    print(f"Here is the decoded result: {word}")

def encrypt(original_text, shift_amount):
    word=""
    for lettar in original_text:
        shift_lett=alphabet[alphabet.index(lettar)+shift_amount]
        word+=shift_lett

    print(f"Here is the encoded result: {word}")
def caesar(original_text, shift_amount,direction):
    if direction=='encode':
        encrypt(original_text=text, shift_amount=shift)
    elif direction=='decode':
         decrypt(text,shift)



loop='yes'
stop = True
while stop :
    direction = str(input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")).lower()
    text = str(input("Type your message:\n")).lower()
    shift = int(input("Type the shift number:\n"))
    caesar(text,shift, direction)
    loop = input("Type 'yes' if you want to go again. Otherwise, type 'no'.").lower()
    if loop=='no':
        stop=False
        print("good bye")

