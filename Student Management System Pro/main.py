
import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog, Canvas
from database import Database
import csv
import re


# =====================================================
# THEME
# =====================================================

ctk.set_appearance_mode("dark")

BG = "#171321"
SIDEBAR = "#211832"
CARD = "#29213A"
CARD_LIGHT = "#352847"
PURPLE = "#9565E8"
PURPLE_HOVER = "#7D4BD0"
LAVENDER = "#C4A7FF"
PINK = "#D98ACD"
GREEN = "#65C99A"
RED = "#E87991"
CYAN = "#72C9D9"
TEXT = "#F7F1FF"
MUTED = "#B4A9C5"
BORDER = "#443653"


# =====================================================
# MAIN APPLICATION
# =====================================================

class StudentManagementApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Student Management System Pro")
        self.geometry("1280x800")
        self.minsize(1050, 680)
        self.configure(fg_color=BG)

        self.db = Database()
        self.current_page = "dashboard"

        self.show_login()

    # =================================================
    # LOGIN SCREEN
    # =================================================

    def show_login(self):

        self.login_frame = ctk.CTkFrame(
            self,
            fg_color=BG,
            corner_radius=0
        )
        self.login_frame.pack(fill="both", expand=True)

        login_card = ctk.CTkFrame(
            self.login_frame,
            width=420,
            height=540,
            fg_color=CARD,
            corner_radius=24,
            border_width=1,
            border_color=BORDER
        )
        login_card.place(relx=0.5, rely=0.5, anchor="center")
        login_card.pack_propagate(False)

        ctk.CTkLabel(
            login_card,
            text="✦ SMS PRO",
            font=("Arial", 32, "bold"),
            text_color=LAVENDER
        ).pack(pady=(45, 5))

        ctk.CTkLabel(
            login_card,
            text="STUDENT MANAGEMENT SYSTEM",
            font=("Arial", 11, "bold"),
            text_color=MUTED
        ).pack(pady=(0, 30))

        ctk.CTkLabel(
            login_card,
            text="Welcome Back!",
            font=("Arial", 24, "bold"),
            text_color=TEXT
        ).pack(pady=(0, 8))

        ctk.CTkLabel(
            login_card,
            text="Sign in to continue",
            font=("Arial", 13),
            text_color=MUTED
        ).pack(pady=(0, 25))

        ctk.CTkLabel(
            login_card,
            text="Username",
            font=("Arial", 12, "bold"),
            text_color=MUTED
        ).pack(anchor="w", padx=45)

        self.username_entry = ctk.CTkEntry(
            login_card,
            width=330,
            height=43,
            placeholder_text="Enter username",
            fg_color=BG,
            border_color=BORDER
        )
        self.username_entry.pack(pady=(6, 18))

        ctk.CTkLabel(
            login_card,
            text="Password",
            font=("Arial", 12, "bold"),
            text_color=MUTED
        ).pack(anchor="w", padx=45)

        self.password_entry = ctk.CTkEntry(
            login_card,
            width=330,
            height=43,
            placeholder_text="Enter password",
            show="*",
            fg_color=BG,
            border_color=BORDER
        )
        self.password_entry.pack(pady=(6, 25))

        ctk.CTkButton(
            login_card,
            text="Sign In",
            width=330,
            height=45,
            corner_radius=12,
            fg_color=PURPLE,
            hover_color=PURPLE_HOVER,
            command=self.login
        ).pack()

        ctk.CTkLabel(
            login_card,
            text="Demo account: admin / admin123",
            font=("Arial", 11),
            text_color=MUTED
        ).pack(pady=22)

        self.password_entry.bind(
            "<Return>",
            lambda event: self.login()
        )

    def login(self):

        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        if username == "admin" and password == "admin123":

            if not self.db.connect():

                messagebox.showerror(
                    "Database Error",
                    "Could not connect to MySQL."
                )
                return

            self.db.close()

            self.login_frame.destroy()
            self.create_layout()
            self.show_dashboard()

        else:

            messagebox.showerror(
                "Login Failed",
                "Incorrect username or password."
            )

    # =================================================
    # MAIN LAYOUT
    # =================================================

    def create_layout(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=235,
            corner_radius=0,
            fg_color=SIDEBAR
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="✦ SMS PRO",
            font=("Arial", 28, "bold"),
            text_color=LAVENDER
        ).pack(pady=(35, 5))

        ctk.CTkLabel(
            self.sidebar,
            text="STUDENT MANAGEMENT",
            font=("Arial", 10, "bold"),
            text_color=MUTED
        ).pack(pady=(0, 40))

        self.nav_button("⌂   Dashboard", self.show_dashboard)
        self.nav_button("▤   Students", self.show_students)
        self.nav_button("▥   Reports", self.show_reports)

        ctk.CTkFrame(
            self.sidebar,
            height=1,
            fg_color=BORDER
        ).pack(fill="x", padx=20, pady=25)

        ctk.CTkLabel(
            self.sidebar,
            text="SYSTEM STATUS",
            font=("Arial", 10, "bold"),
            text_color=MUTED
        ).pack(anchor="w", padx=22, pady=(0, 8))

        ctk.CTkLabel(
            self.sidebar,
            text="●  MySQL Connected",
            font=("Arial", 12),
            text_color=GREEN
        ).pack(anchor="w", padx=22)

        ctk.CTkButton(
            self.sidebar,
            text="Log Out",
            command=self.logout,
            height=40,
            fg_color=CARD_LIGHT,
            hover_color=BORDER
        ).pack(side="bottom", fill="x", padx=18, pady=25)

        self.content = ctk.CTkFrame(
            self,
            fg_color=BG,
            corner_radius=0
        )
        self.content.pack(
            side="right",
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

    def nav_button(self, title, command):

        ctk.CTkButton(
            self.sidebar,
            text=title,
            command=command,
            height=50,
            corner_radius=12,
            fg_color="transparent",
            hover_color=CARD_LIGHT,
            text_color=TEXT,
            anchor="w",
            font=("Arial", 14, "bold")
        ).pack(fill="x", padx=15, pady=5)

    def logout(self):

        if messagebox.askyesno(
            "Log Out",
            "Are you sure you want to log out?"
        ):
            for widget in self.winfo_children():
                widget.destroy()

            self.current_page = "login"
            self.show_login()

    def clear_content(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    def page_title(self, title, subtitle):

        ctk.CTkLabel(
            self.content,
            text=title,
            font=("Arial", 31, "bold"),
            text_color=TEXT
        ).pack(anchor="w", pady=(0, 5))

        ctk.CTkLabel(
            self.content,
            text=subtitle,
            font=("Arial", 13),
            text_color=MUTED
        ).pack(anchor="w", pady=(0, 25))

    # =================================================
    # STATISTIC CARDS
    # =================================================

    def stat_card(self, parent, title, value,
                  accent=PURPLE, symbol="✦"):

        card = ctk.CTkFrame(
            parent,
            fg_color=CARD,
            corner_radius=18,
            height=140,
            border_width=1,
            border_color=BORDER
        )

        card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=8
        )

        card.pack_propagate(False)

        ctk.CTkLabel(
            card,
            text=symbol,
            font=("Arial", 24, "bold"),
            text_color=accent
        ).pack(anchor="w", padx=20, pady=(12, 0))

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 13),
            text_color=MUTED
        ).pack(anchor="w", padx=20, pady=(3, 0))

        ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 26, "bold"),
            text_color=TEXT
        ).pack(anchor="w", padx=20)

    # =================================================
    # DASHBOARD
    # =================================================

    def show_dashboard(self):

        self.current_page = "dashboard"
        self.clear_content()

        self.page_title(
            "Dashboard",
            "Welcome back! Here is your student overview."
        )

        stats = self.db.get_stats()

        cards = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )
        cards.pack(fill="x", pady=10)

        self.stat_card(
            cards, "Total Students",
            str(stats["students"]), PURPLE, "♙"
        )

        self.stat_card(
            cards, "Active Courses",
            str(stats["courses"]), PINK, "▤"
        )

        self.stat_card(
            cards, "Database Status",
            "Connected", GREEN, "●"
        )

        welcome = ctk.CTkFrame(
            self.content,
            fg_color=CARD,
            corner_radius=20,
            border_width=1,
            border_color=BORDER
        )
        welcome.pack(fill="x", pady=(30, 15))

        ctk.CTkLabel(
            welcome,
            text="Your Academic Management Hub",
            font=("Arial", 23, "bold"),
            text_color=LAVENDER
        ).pack(anchor="w", padx=25, pady=(22, 8))

        ctk.CTkLabel(
            welcome,
            text="Manage student information, organize courses "
                 "and monitor academic records in one place.",
            font=("Arial", 13),
            text_color=MUTED
        ).pack(anchor="w", padx=25)

        ctk.CTkButton(
            welcome,
            text="+  Add New Student",
            command=self.add_student_form,
            height=43,
            width=190,
            fg_color=PURPLE,
            hover_color=PURPLE_HOVER
        ).pack(anchor="w", padx=25, pady=22)

        ctk.CTkLabel(
            self.content,
            text="Recent Student Records",
            font=("Arial", 21, "bold"),
            text_color=TEXT
        ).pack(anchor="w", pady=(10, 12))

        recent_frame = ctk.CTkFrame(
            self.content,
            fg_color=CARD,
            corner_radius=15
        )
        recent_frame.pack(fill="x")

        recent = self.db.get_students()[:5]

        if recent:

            for student in recent:

                row = ctk.CTkFrame(
                    recent_frame,
                    fg_color="transparent"
                )
                row.pack(fill="x", padx=20, pady=8)

                ctk.CTkLabel(
                    row,
                    text=student["full_name"],
                    font=("Arial", 13, "bold"),
                    text_color=TEXT
                ).pack(side="left")

                ctk.CTkLabel(
                    row,
                    text=student["course"] or "No course",
                    font=("Arial", 12),
                    text_color=LAVENDER
                ).pack(side="right")

        else:

            ctk.CTkLabel(
                recent_frame,
                text="No student records yet.",
                text_color=MUTED
            ).pack(pady=20)

    # =================================================
    # STUDENTS PAGE
    # =================================================

    def show_students(self):

        self.current_page = "students"
        self.clear_content()

        self.page_title(
            "Student Management",
            "Manage, search and organize student records."
        )

        toolbar = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )
        toolbar.pack(fill="x", pady=(0, 18))

        self.search_entry = ctk.CTkEntry(
            toolbar,
            placeholder_text="Search name, email or course...",
            width=290,
            height=42,
            fg_color=CARD,
            border_color=BORDER
        )
        self.search_entry.pack(side="left", padx=(0, 8))

        ctk.CTkButton(
            toolbar,
            text="Search",
            command=self.search_students,
            height=42,
            fg_color=PURPLE,
            hover_color=PURPLE_HOVER
        ).pack(side="left", padx=4)

        ctk.CTkButton(
            toolbar,
            text="Show All",
            command=self.refresh_table,
            height=42,
            fg_color=CARD_LIGHT,
            hover_color=BORDER
        ).pack(side="left", padx=4)

        ctk.CTkButton(
            toolbar,
            text="Export CSV",
            command=self.export_csv,
            height=42,
            fg_color=GREEN,
            hover_color="#409D76"
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            toolbar,
            text="+ Add Student",
            command=self.add_student_form,
            height=42,
            fg_color=PURPLE,
            hover_color=PURPLE_HOVER
        ).pack(side="right", padx=5)

        table_frame = ctk.CTkFrame(
            self.content,
            fg_color=CARD,
            corner_radius=16,
            border_width=1,
            border_color=BORDER
        )
        table_frame.pack(fill="both", expand=True)

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=CARD,
            foreground=TEXT,
            fieldbackground=CARD,
            rowheight=43,
            font=("Arial", 11),
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#49365F",
            foreground="#FFFFFF",
            font=("Arial", 11, "bold"),
            relief="flat"
        )

        style.map(
            "Treeview",
            background=[("selected", "#754DB5")],
            foreground=[("selected", "#FFFFFF")]
        )

        columns = ("ID", "Name", "Age", "Email", "Course")
        widths = [60, 200, 70, 250, 190]

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for col, width in zip(columns, widths):
            self.table.heading(col, text=col)
            self.table.column(
                col,
                width=width,
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        scrollbar.pack(
            side="right",
            fill="y",
            pady=10
        )

        actions = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )
        actions.pack(fill="x", pady=15)

        ctk.CTkButton(
            actions,
            text="View Details",
            command=self.view_student_details,
            width=145,
            height=42,
            fg_color=CYAN,
            hover_color="#4AA8B8",
            text_color="#171321"
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            actions,
            text="Edit Selected",
            command=self.edit_student,
            width=145,
            height=42,
            fg_color="#7250AD",
            hover_color="#5E3D99"
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            actions,
            text="Delete Selected",
            command=self.delete_student,
            width=155,
            height=42,
            fg_color=RED,
            hover_color="#C65C78"
        ).pack(side="left", padx=5)

        self.refresh_table()

    # =================================================
    # TABLE FUNCTIONS
    # =================================================

    def refresh_table(self):

        if not hasattr(self, "table"):
            return

        for item in self.table.get_children():
            self.table.delete(item)

        for student in self.db.get_students():

            self.table.insert(
                "",
                "end",
                values=(
                    student["id"],
                    student["full_name"],
                    student["age"],
                    student["email"],
                    student["course"]
                )
            )

    def search_students(self):

        query = self.search_entry.get().strip().lower()

        for item in self.table.get_children():
            self.table.delete(item)

        for student in self.db.get_students():

            searchable = " ".join([
                str(student.get("full_name") or ""),
                str(student.get("email") or ""),
                str(student.get("course") or "")
            ]).lower()

            if query in searchable:

                self.table.insert(
                    "",
                    "end",
                    values=(
                        student["id"],
                        student["full_name"],
                        student["age"],
                        student["email"],
                        student["course"]
                    )
                )

    def get_selected_student(self):

        selected = self.table.selection()

        if not selected:

            messagebox.showwarning(
                "Selection Required",
                "Please select a student first."
            )
            return None

        values = self.table.item(
            selected[0], "values"
        )

        return values

    # =================================================
    # STUDENT DETAILS
    # =================================================

    def view_student_details(self):

        values = self.get_selected_student()

        if not values:
            return

        window = ctk.CTkToplevel(self)
        window.title("Student Details")
        window.geometry("470x480")
        window.resizable(False, False)
        window.configure(fg_color=BG)
        window.transient(self)
        window.grab_set()

        ctk.CTkLabel(
            window,
            text="Student Profile",
            font=("Arial", 27, "bold"),
            text_color=LAVENDER
        ).pack(pady=(30, 8))

        ctk.CTkLabel(
            window,
            text=values[1],
            font=("Arial", 21, "bold"),
            text_color=TEXT
        ).pack(pady=(0, 20))

        details = [
            ("Student ID", values[0]),
            ("Full Name", values[1]),
            ("Age", values[2]),
            ("Email Address", values[3] or "Not provided"),
            ("Course", values[4] or "Not specified")
        ]

        for label, value in details:

            row = ctk.CTkFrame(
                window,
                fg_color=CARD,
                corner_radius=10
            )
            row.pack(fill="x", padx=35, pady=6)

            ctk.CTkLabel(
                row,
                text=label,
                font=("Arial", 12),
                text_color=MUTED
            ).pack(side="left", padx=15, pady=12)

            ctk.CTkLabel(
                row,
                text=str(value),
                font=("Arial", 12, "bold"),
                text_color=TEXT
            ).pack(side="right", padx=15)

        ctk.CTkButton(
            window,
            text="Close",
            command=window.destroy,
            width=150,
            height=40,
            fg_color=PURPLE,
            hover_color=PURPLE_HOVER
        ).pack(pady=20)

    # =================================================
    # ADD AND EDIT STUDENT
    # =================================================

    def add_student_form(self):

        self.student_form("Add New Student")

    def edit_student(self):

        values = self.get_selected_student()

        if values:
            self.student_form("Edit Student", values)

    def student_form(self, title, values=None):

        window = ctk.CTkToplevel(self)
        window.title(title)
        window.geometry("450x570")
        window.resizable(False, False)
        window.configure(fg_color=BG)
        window.transient(self)
        window.grab_set()

        ctk.CTkLabel(
            window,
            text=title,
            font=("Arial", 25, "bold"),
            text_color=LAVENDER
        ).pack(pady=25)

        fields = {}

        field_names = [
            ("Full Name", 1),
            ("Age", 2),
            ("Email", 3),
            ("Course", 4)
        ]

        for name, index in field_names:

            ctk.CTkLabel(
                window,
                text=name,
                font=("Arial", 13, "bold"),
                text_color=MUTED
            ).pack(anchor="w", padx=50, pady=(10, 4))

            entry = ctk.CTkEntry(
                window,
                width=350,
                height=40,
                corner_radius=10,
                border_color=BORDER,
                fg_color=CARD,
                placeholder_text=f"Enter {name.lower()}"
            )
            entry.pack(padx=40)

            if values:
                entry.insert(0, values[index])

            fields[name] = entry

        def save():

            name = fields["Full Name"].get().strip()
            age_text = fields["Age"].get().strip()
            email = fields["Email"].get().strip()
            course = fields["Course"].get().strip()

            if not name or not age_text:

                messagebox.showwarning(
                    "Validation",
                    "Full Name and Age are required.",
                    parent=window
                )
                return

            try:
                age = int(age_text)

                if not 1 <= age <= 120:
                    raise ValueError

            except ValueError:

                messagebox.showwarning(
                    "Validation",
                    "Age must be between 1 and 120.",
                    parent=window
                )
                return

            if email and not re.fullmatch(
                r"[^@\s]+@[^@\s]+\.[^@\s]+",
                email
            ):

                messagebox.showwarning(
                    "Validation",
                    "Please enter a valid email address.",
                    parent=window
                )
                return

            if values:

                success = self.db.update_student(
                    values[0], name, age, email, course
                )

            else:

                success = self.db.add_student(
                    name, age, email, course
                )

            if success:

                messagebox.showinfo(
                    "Success",
                    "Student saved successfully!",
                    parent=window
                )

                window.destroy()

                if self.current_page == "students":
                    self.show_students()
                elif self.current_page == "reports":
                    self.show_reports()
                else:
                    self.show_dashboard()

            else:

                messagebox.showerror(
                    "Database Error",
                    "Could not save student.",
                    parent=window
                )

        ctk.CTkButton(
            window,
            text="Save Student",
            command=save,
            width=220,
            height=45,
            corner_radius=12,
            fg_color=PURPLE,
            hover_color=PURPLE_HOVER
        ).pack(pady=30)

    # =================================================
    # DELETE STUDENT
    # =================================================

    def delete_student(self):

        values = self.get_selected_student()

        if not values:
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete {values[1]}?"
        )

        if confirm:

            if self.db.delete_student(values[0]):

                messagebox.showinfo(
                    "Success",
                    "Student deleted successfully."
                )

                self.refresh_table()

            else:

                messagebox.showerror(
                    "Error",
                    "Could not delete student."
                )

    # =================================================
    # REPORTS AND CHARTS
    # =================================================

    def show_reports(self):

        self.current_page = "reports"
        self.clear_content()

        self.page_title(
            "Reports & Analytics",
            "Visual overview of student and course statistics."
        )

        students = self.db.get_students()
        stats = self.db.get_stats()

        cards = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )
        cards.pack(fill="x", pady=8)

        self.stat_card(
            cards, "Total Students",
            str(stats["students"]), PURPLE, "♙"
        )

        self.stat_card(
            cards, "Active Courses",
            str(stats["courses"]), PINK, "▤"
        )

        distribution = {}

        for student in students:

            course = student.get("course") or "Not specified"

            distribution[course] = (
                distribution.get(course, 0) + 1
            )

        ctk.CTkLabel(
            self.content,
            text="Course Distribution Chart",
            font=("Arial", 22, "bold"),
            text_color=TEXT
        ).pack(anchor="w", pady=(25, 12))

        chart_frame = ctk.CTkFrame(
            self.content,
            fg_color=CARD,
            corner_radius=16,
            border_width=1,
            border_color=BORDER
        )
        chart_frame.pack(fill="both", expand=True)

        chart = Canvas(
            chart_frame,
            bg=CARD,
            highlightthickness=0,
            height=310
        )
        chart.pack(fill="both", expand=True, padx=15, pady=15)

        def draw_chart(event=None):

            chart.delete("all")

            width = chart.winfo_width()
            height = chart.winfo_height()

            if not distribution:

                chart.create_text(
                    width / 2,
                    height / 2,
                    text="No student data available",
                    fill=MUTED,
                    font=("Arial", 15)
                )
                return

            colors = [
                PURPLE, PINK, CYAN,
                GREEN, "#E5B86B", "#9B8AE8"
            ]

            max_count = max(distribution.values())
            items = list(distribution.items())

            left = 155
            right = width - 65
            top = 30
            row_height = min(
                55,
                max(30, (height - 50) / len(items))
            )

            for index, (course, count) in enumerate(items):

                y = top + index * row_height

                chart.create_text(
                    left - 12,
                    y + 12,
                    text=course[:18],
                    fill=TEXT,
                    anchor="e",
                    font=("Arial", 10)
                )

                bar_width = (
                    (right - left) * count / max_count
                )

                chart.create_rectangle(
                    left,
                    y,
                    left + bar_width,
                    y + 25,
                    fill=colors[index % len(colors)],
                    outline=""
                )

                chart.create_text(
                    min(left + bar_width + 25, width - 25),
                    y + 12,
                    text=str(count),
                    fill=TEXT,
                    font=("Arial", 11, "bold")
                )

        chart.bind("<Configure>", draw_chart)
        chart.after(100, draw_chart)

        ctk.CTkButton(
            self.content,
            text="Export Report to CSV",
            command=self.export_csv,
            width=220,
            height=45,
            fg_color=GREEN,
            hover_color="#409D76"
        ).pack(anchor="w", pady=20)

    # =================================================
    # CSV EXPORT
    # =================================================

    def export_csv(self):

        students = self.db.get_students()

        if not students:

            messagebox.showwarning(
                "No Data",
                "There are no student records to export."
            )
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile="student_report.csv"
        )

        if not path:
            return

        try:

            with open(
                path,
                "w",
                newline="",
                encoding="utf-8-sig"
            ) as file:

                writer = csv.writer(file)

                writer.writerow([
                    "ID",
                    "Full Name",
                    "Age",
                    "Email",
                    "Course"
                ])

                for student in students:

                    writer.writerow([
                        student["id"],
                        student["full_name"],
                        student["age"],
                        student["email"],
                        student["course"]
                    ])

            messagebox.showinfo(
                "Export Successful",
                "Student report exported successfully!"
            )

        except OSError as error:

            messagebox.showerror(
                "Export Error",
                str(error)
            )


# =====================================================
# START APPLICATION
# =====================================================

if __name__ == "__main__":

    app = StudentManagementApp()
    app.mainloop()
