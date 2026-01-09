from tkinter import *
from tkinter import messagebox
import pymysql
from my_api.api import API


class NlpApp:
    def __init__(self):
        self.root = Tk()
        self.root.title("NLP App")
        self.root.geometry("320x520")
        self.root.configure(bg="white")

        self.db_connect()
        self.api = API()

        self.login_gui()
        self.root.mainloop()

    # ---------------- DATABASE ----------------
    def db_connect(self):
        try:
            self.conn = pymysql.connect(
                host="localhost",
                user="root",
                password="Rk110086@",
                database="nlp_app"
            )
            self.cursor = self.conn.cursor()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))
            self.root.destroy()

    # ---------------- COMMON ----------------
    def clear(self):
        for widget in self.root.pack_slaves():
            widget.destroy()

    # ---------------- LOGIN ----------------
    def login_gui(self):
        self.clear()

        Label(self.root, text="Welcome to NLP App",
              font=("Arial", 16), bg="white").pack(pady=15)

        Label(self.root, text="Email", bg="white").pack()
        self.email_input = Entry(self.root, width=35)
        self.email_input.pack(pady=5, ipady=5)

        Label(self.root, text="Password", bg="white").pack()
        self.password_input = Entry(self.root, width=35, show="*")
        self.password_input.pack(pady=5, ipady=5)

        Button(self.root, text="Login", width=15,
               command=self.login_user).pack(pady=10)

        Button(self.root, text="Register",
               command=self.register_gui).pack()

    def login_user(self):
        self.cursor.execute(
            "SELECT * FROM users WHERE email=%s AND password=%s",
            (self.email_input.get(), self.password_input.get())
        )

        if self.cursor.fetchone():
            self.home_gui()
        else:
            messagebox.showerror("Error", "Invalid credentials")

    # ---------------- REGISTER ----------------
    def register_gui(self):
        self.clear()

        Label(self.root, text="Register",
              font=("Arial", 16), bg="white").pack(pady=15)

        Label(self.root, text="Email", bg="white").pack()
        self.email_input = Entry(self.root, width=35)
        self.email_input.pack(pady=5, ipady=5)

        Label(self.root, text="Password", bg="white").pack()
        self.password_input = Entry(self.root, width=35, show="*")
        self.password_input.pack(pady=5, ipady=5)

        Button(self.root, text="Register",
               command=self.register_user).pack(pady=10)

        Button(self.root, text="Back",
               command=self.login_gui).pack()

    def register_user(self):
        try:
            self.cursor.execute(
                "INSERT INTO users(email,password) VALUES(%s,%s)",
                (self.email_input.get(), self.password_input.get())
            )
            self.conn.commit()
            messagebox.showinfo("Success", "Registered Successfully")
            self.login_gui()
        except:
            messagebox.showerror("Error", "Email already exists")

    # ---------------- HOME ----------------
    def home_gui(self):
        self.clear()

        Label(self.root, text="NLP Dashboard",
              font=("Arial", 16), bg="white").pack(pady=15)

        Button(self.root, text="Sentiment Analysis",
               width=25, height=2,
               command=self.sentiment_gui).pack(pady=5)

        Button(self.root, text="Emotion Prediction",
               width=25, height=2,
               command=self.emotion_gui).pack(pady=5)

        Button(self.root, text="Logout",
               command=self.login_gui).pack(pady=20)

    # ---------------- SENTIMENT ----------------
    def sentiment_gui(self):
        self.clear()

        Label(self.root, text="Sentiment Analysis",
              font=("Arial", 16), bg="white").pack(pady=10)

        self.text_input = Entry(self.root, width=35)
        self.text_input.pack(pady=5, ipady=5)

        Button(self.root, text="Analyze",
               command=self.do_sentiment).pack(pady=5)

        self.result = Label(self.root, text="", bg="white", font=("Arial", 12))
        self.result.pack(pady=10)

        Button(self.root, text="Back",
               command=self.home_gui).pack()

    def do_sentiment(self):
        text = self.text_input.get()
        if not text:
            messagebox.showerror("Error", "Enter text")
            return

        try:
            result = self.api.sentiment(text)
            self.result.config(text=f"Sentiment: {result}")
        except Exception as e:
            messagebox.showerror("API Error", str(e))

    # ---------------- EMOTION ----------------
    def emotion_gui(self):
        self.clear()

        Label(self.root, text="Emotion Prediction",
              font=("Arial", 16), bg="white").pack(pady=10)

        self.text_input = Entry(self.root, width=35)
        self.text_input.pack(pady=5, ipady=5)

        Button(self.root, text="Predict",
               command=self.do_emotion).pack(pady=5)

        self.result = Label(self.root, text="", bg="white", font=("Arial", 12))
        self.result.pack(pady=10)

        Button(self.root, text="Back",
               command=self.home_gui).pack()

    def do_emotion(self):
        text = self.text_input.get()
        if not text:
            messagebox.showerror("Error", "Enter text")
            return

        try:
            result = self.api.emotion(text)
            self.result.config(text=f"Emotion: {result}")
        except Exception as e:
            messagebox.showerror("API Error", str(e))


# ---------------- RUN ----------------
NlpApp()
