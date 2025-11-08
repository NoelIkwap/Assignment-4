from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Frame, Label, Entry, Button, Style, Checkbutton, Radiobutton, OptionMenu, Combobox

class FeedBackDlg(Toplevel):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        # ----- Window configuration -----
        self.title("✨ Customer Feedback Form")
        self.geometry("650x550")
        self.configure(bg="#f7f9fb")

        # ----- Modern ttk style -----
        style = Style()
        style.theme_use("clam")
        style.configure("TLabel", background="#f7f9fb", font=("Segoe UI", 10))
        style.configure("TButton", padding=6, font=("Segoe UI", 10, "bold"))
        style.configure("Accent.TButton", background="#0078d7", foreground="white")
        style.map("Accent.TButton", background=[("active", "#005a9e")])

        # ----- Section Frame (Personal Info) -----
        frm_personal = Frame(self, padding=10)
        frm_personal.pack(padx=20, pady=15, fill=X)
        Label(frm_personal, text="👤 Personal Information", font=("Segoe UI", 11, "bold")).pack(anchor=W)

        inner1 = Frame(frm_personal, padding=5)
        inner1.pack(fill=X, pady=5)

        Label(inner1, text="First Name:").grid(row=0, column=0, sticky=W, padx=5, pady=5)
        self.txtFirstName = Entry(inner1, width=25)
        self.txtFirstName.grid(row=0, column=1, padx=10)

        Label(inner1, text="Email:").grid(row=1, column=0, sticky=W, padx=5, pady=5)
        self.txtEmail = Entry(inner1, width=35)
        self.txtEmail.grid(row=1, column=1, padx=10)

        # ----- Interests Section -----
        frm_interest = Frame(self, padding=10)
        frm_interest.pack(padx=20, pady=15, fill=X)
        Label(frm_interest, text="🎯 Interests", font=("Segoe UI", 11, "bold")).pack(anchor=W)

        self.electronicsChoice = BooleanVar()
        self.sportsChoice = BooleanVar()
        self.gardeningChoice = BooleanVar()

        inner2 = Frame(frm_interest, padding=5)
        inner2.pack(anchor=W)
        Checkbutton(inner2, text="Electronics", variable=self.electronicsChoice).pack(side=LEFT, padx=10)
        Checkbutton(inner2, text="Sports", variable=self.sportsChoice).pack(side=LEFT, padx=10)
        Checkbutton(inner2, text="Gardening", variable=self.gardeningChoice).pack(side=LEFT, padx=10)

        # ----- Service Feedback Section -----
        frm_service = Frame(self, padding=10)
        frm_service.pack(padx=20, pady=15, fill=X)
        Label(frm_service, text="⭐ Rate Our Service", font=("Segoe UI", 11, "bold")).pack(anchor=W)

        inner3 = Frame(frm_service, padding=5)
        inner3.pack(anchor=W)

        self.serviceFeedback = StringVar(value="2")
        choices = [("Disappointed", "0"), ("Satisfied", "1"), ("Good", "2"), ("Excellent", "3")]
        for text, val in choices:
            Radiobutton(inner3, text=text, variable=self.serviceFeedback, value=val).pack(side=LEFT, padx=10)

        # ----- Location Section -----
        frm_location = Frame(self, padding=10)
        frm_location.pack(padx=20, pady=15, fill=X)
        Label(frm_location, text="📍 Location & Department", font=("Segoe UI", 11, "bold")).pack(anchor=W)

        inner4 = Frame(frm_location, padding=5)
        inner4.pack(fill=X)

        Label(inner4, text="City:").grid(row=0, column=0, padx=5, pady=5, sticky=W)
        self.cities = ["Kampala", "Gulu", "Arua", "Soroti"]
        self.cmbCity = Combobox(inner4, values=self.cities, state="readonly")
        self.cmbCity.set("Kampala")
        self.cmbCity.grid(row=0, column=1, padx=10, pady=5)

        Label(inner4, text="Department:").grid(row=1, column=0, padx=5, pady=5, sticky=W)
        self.departments = ["Sales", "Marketing", "HR", "Technology"]
        self.cmbDept = Combobox(inner4, values=self.departments, state="readonly")
        self.cmbDept.set("HR")
        self.cmbDept.grid(row=1, column=1, padx=10, pady=5)

        # ----- Comments Section -----
        frm_comments = Frame(self, padding=10)
        frm_comments.pack(padx=20, pady=15, fill=BOTH, expand=True)
        Label(frm_comments, text="💬 Additional Comments", font=("Segoe UI", 11, "bold")).pack(anchor=W)
        self.txtComments = Text(frm_comments, height=5, wrap=WORD)
        self.txtComments.pack(fill=BOTH, padx=5, pady=5)

        # ----- Buttons Section -----
        frm_buttons = Frame(self, padding=10)
        frm_buttons.pack(pady=15)
        Button(frm_buttons, text="Submit Feedback", style="Accent.TButton",
               command=self.btnSubmitClick).pack(side=LEFT, padx=10)
        Button(frm_buttons, text="Close", command=self.destroy).pack(side=LEFT, padx=10)

    def btnSubmitClick(self):
        # Collect form data
        name = self.txtFirstName.get()
        email = self.txtEmail.get()
        city = self.cmbCity.get()
        dept = self.cmbDept.get()
        comment = self.txtComments.get("1.0", END).strip()

        if not name or not email:
            messagebox.showwarning("Missing Info", "Please fill out your name and email.")
            return

        # Display feedback summary
        summary = (
            f"Thank you, {name}!\n\n"
            f"📧 Email: {email}\n"
            f"🏙️ City: {city}\n"
            f"🏢 Department: {dept}\n"
            f"🎯 Interests: "
            f"Electronics={'Yes' if self.electronicsChoice.get() else 'No'}, "
            f"Sports={'Yes' if self.sportsChoice.get() else 'No'}, "
            f"Gardening={'Yes' if self.gardeningChoice.get() else 'No'}\n"
            f"⭐ Rating: {self.serviceFeedback.get()}\n\n"
            f"💬 Comments:\n{comment}"
        )

        messagebox.showinfo("Feedback Received", summary)
        self.destroy()
