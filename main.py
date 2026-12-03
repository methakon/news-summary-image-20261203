# News Summary Image Entry for make.fun
# Copies the pre-generated news image to the output directory.
# Uses only standard library to ensure compatibility in the sandbox.
import shutil
import os

def entry():
    # Source image in the repository
    src = os.path.join(os.path.dirname(__file__), 'entry.png')
    # Target path in the output directory
    dest = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    out_file = os.path.join(dest, 'entry.png')

    if not os.path.exists(src):
        print(f"Error: {src} not found")
        return

    # Ensure output directory exists for local testing
    os.makedirs(dest, exist_ok=True)
    
    # Copy the image to the output
    shutil.copy2(src, out_file)
    print(f"Copied {src} to {out_file}")

if __name__ == "__main__":
    entry()
