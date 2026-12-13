import os, shutil
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),"01-cat-is-innocent.png")
def main():
    out="/output/entry.png"
    try:
        os.makedirs("/output",exist_ok=True)
    except OSError:
        out=os.path.join("output","entry.png"); os.makedirs("output",exist_ok=True)
    shutil.copyfile(SRC,out)
    print(out)
if __name__=="__main__":
    main()
