from tkinter import Tk
from MyFrame import MyFrame

def main():
    root = Tk()
    root.geometry("400x300")
    app = MyFrame(root)
    root.mainloop()

if __name__ == "__main__":
    main()
