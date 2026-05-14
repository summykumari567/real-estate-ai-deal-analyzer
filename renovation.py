from PIL import Image
import random

def estimate_renovation_cost(image_file):
    image = Image.open(image_file)

    width, height = image.size

    base_cost = random.randint(5000, 30000)

    if width > 1000:
        base_cost += 5000

    return base_cost