from rembg import remove

with open("example.jpg", "rb") as i:
    with open("output.png", "wb") as o:
        image_data = i.read()
        result = remove(image_data)
        o.write(result)

print("✅ Background removed from example.jpg")