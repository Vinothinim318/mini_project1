# decrypt.py
from PIL import Image

def decode_message(image_path):
    img = Image.open(image_path)
    img = img.convert("RGB")

    binary_data = ""
    for x in range(img.size[0]):
        for y in range(img.size[1]):
            r, g, b = img.getpixel((x, y))

            binary_data += str(r & 1)
            binary_data += str(g & 1)
            binary_data += str(b & 1)

    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]

    message = ""
    for byte in all_bytes:
        char = chr(int(byte, 2))
        message += char
        if "###END###" in message:
            return message.replace("###END###", "")

    return "No hidden message found"
