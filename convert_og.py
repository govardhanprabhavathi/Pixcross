import os
from PIL import Image

def optimize_og_image():
    input_path = "assets/og-image.png"
    output_path = "assets/og-image.jpg"
    
    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found")
        return
        
    try:
        # Open the image
        img = Image.open(input_path)
        
        # Convert to RGB if it's RGBA (to support JPG)
        if img.mode in ('RGBA', 'LA'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            background.paste(img, mask=img.split()[3]) # 3 is the alpha channel
            img = background
        elif img.mode != 'RGB':
            img = img.convert('RGB')
            
        # Resize if width is larger than 1200px (standard OG image size)
        target_width = 1200
        if img.width > target_width:
            ratio = target_width / img.width
            target_height = int(img.height * ratio)
            img = img.resize((target_width, target_height), Image.Resampling.LANCZOS)
            
        # Save as JPG with optimization
        img.save(output_path, "JPEG", quality=85, optimize=True)
        print(f"Successfully converted and optimized. Saved to {output_path}")
        print(f"Original size: {os.path.getsize(input_path) / 1024:.2f} KB")
        print(f"New size: {os.path.getsize(output_path) / 1024:.2f} KB")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    optimize_og_image()
