from tkinter import *
from tkinter.ttk import Frame, Button, Label, Entry, Style
from tkinter import BOTH, END, messagebox, Menu, filedialog
from StudentIDDlg import StudentIDDlg
from LoanCalculator import LoanCalculator
from FeedBackDlg import FeedBackDlg


class MyFrame(Frame):

    def __init__(self, parent):
        Frame.__init__(self, parent)
        self.parent = parent
        self.LCD = None     # Loan calculator object
        self.FBD = None     # Feedback dialog object
        self.initUI()

    def initUI(self):
        # ======= WINDOW STYLE =======
        self.parent.title("🎓 Student Utility Dashboard")
        self.parent.geometry("600x400")
        self.parent.configure(bg="#f7f9fb")

        self.style = Style()
        self.style.theme_use("clam")

        # Button Styles
        self.style.configure("Main.TButton", padding=6, font=("Segoe UI", 10, "bold"), background="#0078d7", foreground="white")
        self.style.map("Main.TButton", background=[("active", "#005a9e")])
        self.style.configure("Exit.TButton", padding=6, font=("Segoe UI", 10, "bold"), background="#d83b01", foreground="white")
        self.style.map("Exit.TButton", background=[("active", "#a82d01")])

        # ======= MENU BAR =======
        menuBar = Menu(self.parent)
        mnuFile = Menu(menuBar, tearoff=0)
        menuBar.add_cascade(label="File", menu=mnuFile)
        mnuFile.add_command(label="Open", command=self.mnuOpenFileClick)
        mnuFile.add_command(label="Save", command=self.mnuSaveFileClick)
        mnuFile.add_separator()
        mnuFile.add_command(label="Exit", command=self.exitButtonClick)

        mnuLoan = Menu(menuBar, tearoff=0)
        menuBar.add_cascade(label="Loan Processing", menu=mnuLoan)
        mnuLoan.add_command(label="Loan Calculator", command=self.loanCalcButtonClick)
        mnuLoan.add_separator()
        mnuLoan.add_command(label="Provide Feedback", command=self.mnuShowFeedbackClick)

        self.parent.config(menu=menuBar)

        # ======= TITLE LABEL =======
        lblTitle = Label(self, text="🎓 Welcome to the Student Dashboard",
                         font=("Segoe UI", 14, "bold"), background="#f7f9fb", foreground="#0078d7")
        lblTitle.pack(pady=20)

        # ======= MAIN FRAME =======
        container = Frame(self, padding=20, relief="flat", style="Card.TFrame")
        container.pack(fill=BOTH, expand=True, padx=30, pady=10)

        # Student ID Controls
        Label(container, text="Student ID:", background="#f7f9fb", font=("Segoe UI", 10, "bold")).grid(row=0, column=0, sticky=W, padx=5, pady=5)

        self.txtID = Entry(container, foreground="#333", font=("Segoe UI", 10))
        self.txtID.grid(row=0, column=1, padx=10, pady=5, ipadx=30)
        self.txtID.configure(state="readonly")

        btnGetID = Button(container, text="Get Student ID", style="Main.TButton", command=self.btnGetStudentIDClick)
        btnGetID.grid(row=0, column=2, padx=10, pady=5)

        # Loan Calculator button
        btnLoanCalc = Button(container, text="Open Loan Calculator", style="Main.TButton", command=self.loanCalcButtonClick)
        btnLoanCalc.grid(row=1, column=1, pady=10)

        # Feedback button
        btnFeedback = Button(container, text="Provide Feedback", style="Main.TButton", command=self.mnuShowFeedbackClick)
        btnFeedback.grid(row=2, column=1, pady=10)

        # Exit button
        btnExit = Button(container, text="Exit Application", style="Exit.TButton", command=self.exitButtonClick)
        btnExit.grid(row=3, column=1, pady=10)

        self.pack(fill=BOTH, expand=True)

        # ======= FOOTER =======
        lblFooter = Label(self, text="© 2025 Student App | Built with Tkinter",
                          background="#f7f9fb", font=("Segoe UI", 9), foreground="#666")
        lblFooter.pack(side=BOTTOM, pady=10)

    # ======= BUTTON HANDLERS =======
    def exitButtonClick(self):
        if messagebox.askokcancel("Confirm Exit", "Are you sure you want to close the application?"):
            self.parent.destroy()

    def btnGetStudentIDClick(self):
        dlg = StudentIDDlg("your ID", "Student ID?", "Please Enter your Student ID:")
        dlg.grab_set()
        self.wait_window(dlg)

        self.txtID.configure(state="normal")
        self.txtID.delete(0, END)
        self.txtID.insert(0, dlg.getID())
        self.txtID.configure(state="readonly")

        print(f"Student ID Entered: {dlg.getID()}")

    def loanCalcButtonClick(self):
        if self.LCD is None or not self.LCD.winfo_exists():
            self.LCD = LoanCalculator()
        else:
            self.LCD.focus()

    def mnuShowFeedbackClick(self):
        if self.FBD is None or not self.FBD.winfo_exists():
            self.FBD = FeedBackDlg()
        else:
            self.FBD.focus()

    def mnuOpenFileClick(self):
        filetypes = [("All files", ".*"), ("Image files", ".jpg .png .jpeg")]
        fname = filedialog.askopenfilename(title="Open File", filetypes=filetypes)
        if fname:
            messagebox.showinfo("File Selected", f"You selected:\n{fname}")

    def mnuSaveFileClick(self):
        messagebox.showinfo("Save File", "Save functionality coming soon!")
