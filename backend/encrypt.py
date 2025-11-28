from PIL import Image
import io
import os
import uuid

UPLOAD_DIR = "encrypted_images"

os.makedirs(UPLOAD_DIR, exist_ok=True)

def encode_message(image_bytes: bytes, message: str) -> str:
    """Hide a secret message inside an image."""

    # Open original image
    image = Image.open(io.BytesIO(image_bytes))
    image = image.convert("RGB")

    encoded = image.copy()
    width, height = image.size
    message += "<<<END>>>"   # message terminator
    msg_index = 0
    msg_len = len(message)

    for x in range(width):
        for y in range(height):
            if msg_index >= msg_len:
                break

            r, g, b = image.getpixel((x, y))
            ascii_val = ord(message[msg_index])

            encoded.putpixel((x, y), (r, g, ascii_val))
            msg_index += 1

    # Save encrypted image
    file_name = f"encrypted_{uuid.uuid4().hex}.png"
    save_path = os.path.join(UPLOAD_DIR, file_name)
    encoded.save(save_path, "PNG")

    return save_path
