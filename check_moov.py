import os

def check_moov_atom(filepath):
    try:
        with open(filepath, 'rb') as f:
            size_bytes = f.read(4)
            type_bytes = f.read(4)
            if not size_bytes or not type_bytes:
                return "Empty file"
            
            first_atom = type_bytes.decode('ascii', errors='ignore')
            size = int.from_bytes(size_bytes, byteorder='big')
            
            f.seek(size)
            next_size_bytes = f.read(4)
            next_type_bytes = f.read(4)
            
            if next_type_bytes:
                next_atom = next_type_bytes.decode('ascii', errors='ignore')
                if next_atom == 'moov':
                    return "Web Optimized (moov at start)"
                else:
                    return f"Not Web Optimized (moov at end) - Second atom is {next_atom}"
            return "Unknown"
    except Exception as e:
        return str(e)

print("lg_xl:", check_moov_atom(r'C:\Users\Govardhan\Documents\GitHub\myagencyweb\assets\lg_xl_hero_bg.mp4'))
print("sm_md:", check_moov_atom(r'C:\Users\Govardhan\Documents\GitHub\myagencyweb\assets\sm_md_hero_bg.mp4'))
