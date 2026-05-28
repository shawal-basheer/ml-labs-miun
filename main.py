import os
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

CATS_DIR = 'cats'
DOGS_DIR = 'dogs'

# Only count jpg files
cats_files = [f for f in os.listdir(CATS_DIR) if f.endswith('.jpg')]
dogs_files = [f for f in os.listdir(DOGS_DIR) if f.endswith('.jpg')]

print("Cats:", len(cats_files))
print("Dogs:", len(dogs_files))

# Look at a few image sizes
for filename in cats_files[:5]:
    img = Image.open(os.path.join(CATS_DIR, filename))
    print(f"{filename}: size={img.size}, mode={img.mode}")