import os

LINE = "Desperate scratching under the sofa signaled a critical ball emergency that only gentle human hands could solve.\n"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    
    if not (1 <= len(LINE) <= 160 and LINE.count("\n") == 1 and LINE.endswith("\n")):
        raise ValueError("Invalid length or newline count")
        
    with open(path, "w") as f:
        f.write(LINE)
        
    try:
        if out_dir != "/output":
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w") as f:
                f.write(LINE)
    except Exception:
        pass
        
    print(f"Successfully processed {LINE} at {path}. Have a wonderful day!")

if __name__ == "__main__":
    main()
