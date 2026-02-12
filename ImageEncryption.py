from PIL import Image
import numpy as np
import random

def encrypt_image(image_path, key, output_path):
    img = Image.open(image_path)
    img_array = np.array(img)
    
    # XOR step
    img_array = img_array ^ key
    
    # Flatten and shuffle
    flat = img_array.flatten()
    
    random.seed(key)
    indices = list(range(len(flat)))
    random.shuffle(indices)
    
    shuffled = flat[indices]
    
    encrypted_array = shuffled.reshape(img_array.shape)
    encrypted_img = Image.fromarray(encrypted_array.astype('uint8'))
    encrypted_img.save(output_path)
    print("Image encrypted successfully!")

def decrypt_image(image_path, key, output_path):
    img = Image.open(image_path)
    img_array = np.array(img)
    
    flat = img_array.flatten()
    
    random.seed(key)
    indices = list(range(len(flat)))
    random.shuffle(indices)
    
    # Reverse shuffle
    unshuffled = np.zeros_like(flat)
    for i, idx in enumerate(indices):
        unshuffled[idx] = flat[i]
    
    unshuffled = unshuffled.reshape(img_array.shape)
    
    # XOR again to restore
    decrypted_array = unshuffled ^ key
    
    decrypted_img = Image.fromarray(decrypted_array.astype('uint8'))
    decrypted_img.save(output_path)
    print("Image decrypted successfully!")

if __name__ == "__main__":
    print("1. Encrypt")
    print("2. Decrypt")
    
    choice = input("Choose option: ")
    image_path = input("Enter image path: ")
    key = int(input("Enter numeric key (0-255): "))
    output_path = input("Enter output file name: ")

    if choice == "1":
        encrypt_image(image_path, key, output_path)
    elif choice == "2":
        decrypt_image(image_path, key, output_path)
    else:
        print("Invalid choice")
