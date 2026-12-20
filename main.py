import os

LINE = "I ate your left leather shoe because you delayed my dinner and now I regret nothing except the buckle."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    content = LINE + "\n"
    assert 1 <= len(content) <= 160, "Invalid length"
    assert content.count("\n") == 1, "Invalid newlines"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w") as f:
        f.write(content)
    print("Path:", path, LINE)

if __name__ == "__main__":
    main()
