# Laundry Service Assistant - expanded single-file edition
import os
import sys
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def load_member_ids():
    try:
        with open(os.path.join(BASE_DIR, "members.txt"), encoding="utf-8") as file:
            return {line.strip().upper() for line in file if line.strip()}
    except FileNotFoundError:
        return set()


def save_member_ids(members):
    with open(os.path.join(BASE_DIR, "members.txt"), "w", encoding="utf-8") as file:
        for member in sorted(members):
            file.write(member + "\n")


def return_to_dashboard(window):
    """Close the current module and reopen the main dashboard."""
    try:
        subprocess.Popen([sys.executable, os.path.abspath(__file__)], cwd=BASE_DIR)
    except OSError as error:
        try:
            from tkinter import messagebox
            messagebox.showerror("Navigation Error", str(error))
        except Exception:
            pass
        return
    window.destroy()
if __name__ == "__main__":
    os.chdir(BASE_DIR)

# =================================================================
# MODULE 1: module1.py-Tew Park Yih-260WMD2080
# =================================================================
if __name__ == "__main__" and sys.argv[1:] == ["--module", 'module1.py']:
    from datetime import datetime
    import tkinter as tk
    from tkinter import messagebox, ttk

    # Store all registered customer objects
    customers_list = []

    """
Customer Management System

This program allows users to register, search, view, update and delete
customer information. All operations are performed through the GUI.
Customer records are stored in customers.txt.
"""


    # ---------------------------------------------------------
    # CUSTOMER CLASSES
    # ---------------------------------------------------------

    class Customer:

        def __init__(self, customer_id, customer_name, contact_number, registration_date):
            self.__customer_id = customer_id
            self.__customer_name = customer_name
            self.__contact_number = contact_number
            self.__registration_date = registration_date

        def get_customer_details(self):
            return {
                "Customer ID": self.__customer_id,
                "Customer Name": self.__customer_name,
                "Contact Number": self.__contact_number,
                "Registration Date": self.__registration_date
            }

        def update_customer_details(self, customer_name, contact_number):
            self.__customer_name = customer_name
            self.__contact_number = contact_number


    class RegisteredCustomer(Customer):

        def __init__(self, customer_id, customer_name, contact_number, registration_date):
            super().__init__(
                customer_id,
                customer_name,
                contact_number,
                registration_date
            )

        @staticmethod
        def display_registration_status():
            return "Registered"


    # ---------------------------------------------------------
    # DATABASE FUNCTIONS
    # ---------------------------------------------------------

    def save_customers_to_file(customers):
        """Rewrite customers.txt using the current customer records."""
        try:
            with open("customers.txt", "w", encoding="utf-8") as file:
                for customer in customers:
                    details = customer.get_customer_details()
                    file.write(
                        f'{details["Customer ID"]},'
                        f'{details["Customer Name"]},'
                        f'{details["Contact Number"]},'
                        f'{details["Registration Date"]}\n'
                    )
            return True
        except OSError as e:
            messagebox.showerror("File Error", f"Unable to save customer records:\n{e}")
            return False


    def load_customers_from_file():
        """Load existing customer records once when the program starts."""
        customers_list.clear()

        try:
            with open("customers.txt", "r", encoding="utf-8") as file:
                # Read one record at a time until the end of the file.
                line = file.readline()
                while line:
                    details = line.strip().split(",")

                    if len(details) == 4:
                        customer = RegisteredCustomer(
                            details[0],
                            details[1],
                            details[2],
                            details[3]
                        )
                        customers_list.append(customer)

                    line = file.readline()

        except FileNotFoundError:
            # It is normal for the file not to exist on the first run.
            pass
        except OSError as e:
            messagebox.showerror("File Error", f"Unable to read customer records:\n{e}")


    def find_customer(customer_id):
        """Return the customer with the matching ID, or None."""
        customer_id = customer_id.strip().upper()

        for customer in customers_list:
            details = customer.get_customer_details()

            existing_id = details["Customer ID"].strip().upper()

            if existing_id == customer_id:
                return customer

        return None


    # ---------------------------------------------------------
    # MAIN GUI WINDOW AND LAYOUT
    # ---------------------------------------------------------

    root = tk.Tk()
    root.title("Customer Management System")
    root.geometry("1100x700")
    root.resizable(True, True)
    try:
        root.state("zoomed")
    except tk.TclError:
        pass
    # Dark colour palette matching Modules 2, 3, 4 and 5.
    SIDEBAR_COLOR = "#1E293B"
    SIDEBAR_ACTIVE = "#334155"
    BG_COLOR = "#0F172A"
    WHITE = "#1E293B"
    TEXT_COLOR = "#F8FAFC"
    MUTED_COLOR = "#94A3B8"
    PRIMARY_COLOR = "#2563EB"
    SUCCESS_COLOR = "#22C55E"
    DANGER_COLOR = "#EF4444"
    root.configure(bg=BG_COLOR)

    # Table and form controls matching the shared dark dashboard theme.
    gui_style = ttk.Style(root)
    gui_style.theme_use("clam")
    gui_style.configure("Treeview", background=WHITE, fieldbackground=WHITE,
                         foreground=TEXT_COLOR, rowheight=28, bordercolor="#475569")
    gui_style.configure("Treeview.Heading", background="#334155",
                         foreground=TEXT_COLOR, font=("Arial", 10, "bold"))
    gui_style.map("Treeview", background=[("selected", PRIMARY_COLOR)],
                  foreground=[("selected", "#FFFFFF")])
    gui_style.configure("TScrollbar", background="#334155", troughcolor=BG_COLOR)

    # Sidebar
    sidebar = tk.Frame(root, bg=SIDEBAR_COLOR, width=220)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    brand_label = tk.Label(
        sidebar,
        text="CUSTOMER\nMANAGEMENT",
        font=("Arial", 16, "bold"),
        bg=SIDEBAR_COLOR,
        fg="white",
        justify="left"
    )
    brand_label.pack(anchor="w", padx=20, pady=(28, 35))

    # Main content area
    content_area = tk.Frame(root, bg=BG_COLOR)
    content_area.pack(side="right", fill="both", expand=True)

    page_title = tk.Label(
        content_area,
        text="Dashboard",
        font=("Arial", 22, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    )
    page_title.pack(anchor="w", padx=30, pady=(25, 5))

    page_subtitle = tk.Label(
        content_area,
        text="Manage customer records using the menu on the left.",
        font=("Arial", 10),
        bg=BG_COLOR,
        fg=MUTED_COLOR
    )
    page_subtitle.pack(anchor="w", padx=30, pady=(0, 20))

    page_container = tk.Frame(content_area, bg=BG_COLOR)
    page_container.pack(fill="both", expand=True, padx=30, pady=(0, 25))

    current_page = {"name": None}
    sidebar_buttons = []


    def clear_page():
        for widget in page_container.winfo_children():
            widget.destroy()


    def set_page_heading(title, subtitle=""):
        page_title.config(text=title)
        page_subtitle.config(text=subtitle)


    def make_card(parent, padding=20):
        return tk.Frame(parent, bg=WHITE, padx=padding, pady=padding,
                        highlightthickness=1, highlightbackground="#475569")


    def make_label(parent, text, font=("Arial", 10), **kwargs):
        return tk.Label(
            parent,
            text=text,
            font=font,
            bg=kwargs.pop("bg", WHITE),
            fg=kwargs.pop("fg", TEXT_COLOR),
            **kwargs
        )


    def make_entry(parent, width=35):
        return tk.Entry(
            parent,
            width=width,
            font=("Arial", 11),
            relief="solid",
            bd=1,
            bg=WHITE,
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            highlightthickness=1,
            highlightbackground="#475569",
            highlightcolor=PRIMARY_COLOR
        )


    def make_action_button(parent, text, command, color=PRIMARY_COLOR):
        return tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 10, "bold"),
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=9
        )


    def set_active_sidebar(button):
        for item in sidebar_buttons:
            item.config(bg=SIDEBAR_COLOR)
        button.config(bg=SIDEBAR_ACTIVE)


    # ---------------------------------------------------------
    # DASHBOARD PAGE
    # ---------------------------------------------------------

    def show_dashboard():
        current_page["name"] = "Dashboard"
        set_page_heading(
            "Dashboard",
            "Welcome to the Customer Management System."
        )
        clear_page()

        card = make_card(page_container, padding=25)
        card.pack(fill="x", pady=5)

        make_label(
            card,
            "Welcome!",
            font=("Arial", 20, "bold")
        ).pack(anchor="w")

        make_label(
            card,
            "Choose an operation from the sidebar to manage customer records.",
            font=("Arial", 11),
            fg=MUTED_COLOR
        ).pack(anchor="w", pady=(8, 18))

        count = len(customers_list)
        make_label(
            card,
            f"Total registered customers: {count}",
            font=("Arial", 13, "bold"),
            fg=PRIMARY_COLOR
        ).pack(anchor="w")

        make_label(card, f"Total members: {len(load_member_ids())}",
                   font=("Arial", 13, "bold")).pack(anchor="w", pady=8)


    # ---------------------------------------------------------
    # REGISTER CUSTOMER PAGE
    # ---------------------------------------------------------

    def show_register_page():
        current_page["name"] = "Register"
        set_page_heading(
            "Register Customer",
            "Enter the customer's details below to create a new record."
        )
        clear_page()

        card = make_card(page_container)
        card.pack(anchor="nw", fill="x")

        make_label(card, "Customer ID:").pack(anchor="w", pady=(0, 5))
        customer_id_entry = make_entry(card)
        customer_id_entry.pack(anchor="w", pady=(0, 15))

        make_label(card, "Customer Name:").pack(anchor="w", pady=(0, 5))
        customer_name_entry = make_entry(card)
        customer_name_entry.pack(anchor="w", pady=(0, 15))

        make_label(card, "Contact Number:").pack(anchor="w", pady=(0, 5))
        contact_number_entry = make_entry(card)
        contact_number_entry.pack(anchor="w", pady=(0, 20))

        make_label(card, "Become a member? (5% discount on every payment)").pack(anchor="w")
        member_var = tk.StringVar(value="No")
        for option in ("Yes", "No"):
            tk.Radiobutton(card, text=option, variable=member_var, value=option,
                           bg=WHITE, fg=TEXT_COLOR, selectcolor=BG_COLOR,
                           activebackground=WHITE, activeforeground=TEXT_COLOR).pack(anchor="w")

        def register_customer_gui():
            customer_id = customer_id_entry.get().strip()
            if (len(customer_id) != 4 or customer_id[0] != "C"
                    or not all(char in "0123456789" for char in customer_id[1:])):
                messagebox.showerror("Invalid ID", "Please follow ID format C000 (e.g. C001).")
                return
            customer_name = customer_name_entry.get().strip()
            contact_number = contact_number_entry.get().strip()

            if customer_id == "" or customer_name == "" or contact_number == "":
                messagebox.showerror("Error", "Please fill in all fields!")
                return

            if find_customer(customer_id) is not None:
                messagebox.showerror("Error", "Customer ID already exists!")
                return

            if not contact_number.isdigit():
                messagebox.showerror(
                    "Error",
                    "Contact Number must contain digits only!"
                )
                return

            registration_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            new_customer = RegisteredCustomer(
                customer_id,
                customer_name,
                contact_number,
                registration_date
            )

            try:
                members = load_member_ids()
                old_members = members.copy()
                if member_var.get() == "Yes":
                    members.add(customer_id)
                else:
                    members.discard(customer_id)
                save_member_ids(members)
            except (OSError, UnicodeError) as error:
                messagebox.showerror("File Error", str(error))
                return
            customers_list.append(new_customer)

            if not save_customers_to_file(customers_list):
                customers_list.remove(new_customer)
                try:
                    save_member_ids(old_members)
                except OSError as error:
                    messagebox.showerror("File Error", str(error))
                return

            member_var.set("No")
            messagebox.showinfo("Success", "Customer registered successfully!")

            customer_id_entry.delete(0, tk.END)
            customer_name_entry.delete(0, tk.END)
            contact_number_entry.delete(0, tk.END)

        make_action_button(
            card,
            "Register Customer",
            register_customer_gui,
            SUCCESS_COLOR
        ).pack(anchor="w")


    def show_edit_page():
        set_page_heading("Edit Customer", "Load a customer by ID to update or delete their record.")
        clear_page()
        card = make_card(page_container)
        card.pack(fill="x")
        make_label(card, "Customer ID:").pack(anchor="w")
        id_entry = make_entry(card)
        id_entry.pack(anchor="w", pady=5)
        selected = None

        def load_customer():
            nonlocal selected
            selected = find_customer(id_entry.get())
            name_entry.delete(0, tk.END)
            contact_entry.delete(0, tk.END)
            update_button.config(state="disabled")
            delete_button.config(state="disabled")
            if selected is None:
                messagebox.showerror("Error", "Customer not found!")
                return
            details = selected.get_customer_details()
            name_entry.insert(0, details["Customer Name"])
            contact_entry.insert(0, details["Contact Number"])
            update_button.config(state="normal")
            delete_button.config(state="normal")

        make_action_button(card, "Load Customer", load_customer).pack(anchor="w", pady=8)
        make_label(card, "Customer Name:").pack(anchor="w")
        name_entry = make_entry(card)
        name_entry.pack(anchor="w", pady=5)
        make_label(card, "Contact Number:").pack(anchor="w")
        contact_entry = make_entry(card)
        contact_entry.pack(anchor="w", pady=5)

        def update_customer():
            if selected is None or find_customer(id_entry.get()) is not selected:
                messagebox.showerror("Error", "Please load the customer first.")
                return
            name = name_entry.get().strip()
            contact = contact_entry.get().strip()
            if not name or not contact.isdigit():
                messagebox.showerror("Error", "Enter a name and a valid contact number.")
                return
            old = selected.get_customer_details()
            selected.update_customer_details(name, contact)
            if not save_customers_to_file(customers_list):
                selected.update_customer_details(old["Customer Name"], old["Contact Number"])
                return
            messagebox.showinfo("Success", "Customer updated successfully!")

        def delete_customer():
            if selected is None or find_customer(id_entry.get()) is not selected:
                messagebox.showerror("Error", "Please load the customer first.")
                return
            if not messagebox.askyesno("Confirm", "Delete this customer?"):
                return
            try:
                members = load_member_ids()
                old_members = members.copy()
                members.discard(selected.get_customer_details()["Customer ID"].upper())
                save_member_ids(members)
            except (OSError, UnicodeError) as error:
                messagebox.showerror("File Error", str(error))
                return
            customers_list.remove(selected)
            if not save_customers_to_file(customers_list):
                customers_list.append(selected)
                try:
                    save_member_ids(old_members)
                except OSError as error:
                    messagebox.showerror("File Error", str(error))
                return
            messagebox.showinfo("Success", "Customer deleted successfully!")
            show_edit_page()

        update_button = make_action_button(card, "Update", update_customer, SUCCESS_COLOR)
        update_button.pack(side="left", pady=15, padx=(0, 10))
        delete_button = make_action_button(card, "Delete", delete_customer, DANGER_COLOR)
        delete_button.pack(side="left", pady=15)
        update_button.config(state="disabled")
        delete_button.config(state="disabled")


    # ---------------------------------------------------------
    # SIDEBAR NAVIGATION BUTTONS
    # ---------------------------------------------------------

    def add_sidebar_button(text, command):
        button = tk.Button(
            sidebar,
            text=text,
            command=lambda: (set_active_sidebar(button), command()),
            font=("Arial", 11),
            bg=SIDEBAR_COLOR,
            fg="white",
            activebackground=SIDEBAR_ACTIVE,
            activeforeground="white",
            relief="flat",
            anchor="w",
            padx=22,
            pady=12,
            cursor="hand2"
        )
        button.pack(fill="x", padx=8, pady=2)
        sidebar_buttons.append(button)
        return button


    dashboard_button = add_sidebar_button("  Dashboard", show_dashboard)
    register_nav_button = add_sidebar_button("  Register Customer", show_register_page)
    edit_nav_button = add_sidebar_button("  Edit Customer", show_edit_page)

    tk.Frame(sidebar, bg="#475569", height=1).pack(fill="x", padx=15, pady=18)

    exit_button = tk.Button(
        sidebar,
        text="  Back",
        command=lambda: return_to_dashboard(root),
        font=("Arial", 11),
        bg=SIDEBAR_COLOR,
        fg="white",
        activebackground=SIDEBAR_ACTIVE,
        activeforeground="white",
        relief="flat",
        anchor="w",
        padx=22,
        pady=12,
        cursor="hand2"
    )
    exit_button.pack(fill="x", padx=8, pady=2)


    # ---------------------------------------------------------
    # START PROGRAM
    # ---------------------------------------------------------

    load_customers_from_file()
    set_active_sidebar(dashboard_button)
    show_dashboard()

    # The GUI starts immediately. No input() or Console Menu is required.
    root.mainloop()

    raise SystemExit(0)

# =================================================================
# MODULE 2: module2.py-Evan Tey Khai Yang-260WMD2513
# =================================================================
if __name__ == "__main__" and sys.argv[1:3] == ["--module", 'module2.py']:
    """
AMCS1034 - Laundry Service Assistant App
Module 2: Laundry Order Management Module
Features: create, view, search, update and delete laundry orders
"""

    import json                              # predefined module: file storage
    import os                                # predefined module: check file exists
    from datetime import datetime            # predefined module: order date/time
    import tkinter as tk                     # predefined module: GUI
    from tkinter import ttk, messagebox

    ORDERS_FILE = "orders.json"
    CUSTOMERS_FILE = "customers.txt"         # written by Module 1
    SERVICES = ("Washing", "Drying", "Ironing")   # tuple: fixed list of services
    VALID_SERVICES = set(SERVICES)                # set: used to validate services
    STATUSES = ("Pending", "Completed")


    # ---------------------------------------------------------------
    # Classes (encapsulation + inheritance)
    # ---------------------------------------------------------------
    class Record:
        """Base class: every record has a read-only ID."""

        def __init__(self, record_id):
            self.__record_id = record_id      # private attribute

        @property
        def record_id(self):
            return self.__record_id


    class Order(Record):
        """A laundry order. Inherits from Record."""

        def __init__(self, order_id, customer_id, weight, services,
                     status="Pending", created=None):
            super().__init__(order_id)
            self.__customer_id = customer_id
            self.weight = weight              # uses setter (validated)
            self.services = services          # uses setter (validated)
            self.status = status              # uses setter (validated)
            self.__created = created or datetime.now().strftime("%Y-%m-%d %H:%M")

        # --- getters and setters (encapsulation) ---
        @property
        def customer_id(self):
            return self.__customer_id

        @customer_id.setter
        def customer_id(self, value):
            self.__customer_id = value

        @property
        def weight(self):
            return self.__weight

        @weight.setter
        def weight(self, value):
            if value <= 0:
                raise ValueError("Weight must be more than 0 kg.")
            self.__weight = value

        @property
        def services(self):
            return self.__services

        @services.setter
        def services(self, value):
            if len(value) == 0 or not set(value) <= VALID_SERVICES:
                raise ValueError("Please choose at least one valid service.")
            self.__services = list(value)

        @property
        def status(self):
            return self.__status

        @status.setter
        def status(self, value):
            if value not in STATUSES:
                raise ValueError("Status must be Pending or Completed.")
            self.__status = value

        @property
        def created(self):
            return self.__created

        def to_dict(self):
            """Convert the order to a dictionary for saving."""
            return {"order_id": self.record_id, "customer_id": self.customer_id,
                    "weight": self.weight, "services": self.services,
                    "status": self.status, "created": self.created}

        @staticmethod
        def from_dict(d):
            return Order(d["order_id"], d["customer_id"], d["weight"],
                         d["services"], d["status"], d["created"])


    # ---------------------------------------------------------------
    # File processing and helper functions
    # ---------------------------------------------------------------
    def load_orders():
        """Read orders.json and return a dictionary {order_id: Order}."""
        orders = {}
        if not os.path.exists(ORDERS_FILE):
            return orders
        try:
            with open(ORDERS_FILE, "r") as file:
                for d in json.load(file):
                    order = Order.from_dict(d)
                    orders[order.record_id] = order
        except (json.JSONDecodeError, KeyError, ValueError):
            messagebox.showwarning("File Error", "orders.json is damaged. Starting empty.")
        return orders


    def save_orders(orders):
        """Write all orders to orders.json."""
        with open(ORDERS_FILE, "w") as file:
            json.dump([o.to_dict() for o in orders.values()], file, indent=4)


    def load_customers():
        """Read registered customers from Module 1 -> {customer_id: name}."""
        customers = {}
        try:
            with open(CUSTOMERS_FILE, "r") as file:
                for line in file:
                    parts = line.strip().split(",")   # id,name,contact,date
                    if len(parts) == 4:
                        customers[parts[0]] = parts[1]   # dict removes duplicate IDs
        except OSError:
            pass                                      # file missing -> no customers
        return customers


    def format_order_id(text):
        """String processing: clean and validate an Order ID like O001."""
        text = text.strip().upper()
        if len(text) < 2 or text[0] != "O" or not text[1:].isdigit():
            raise ValueError("Order ID must look like O001.")
        return text


    def next_order_id(orders):
        """Suggest the next free Order ID."""
        number = len(orders) + 1
        while f"O{number:03d}" in orders:     # keep going until the ID is unused
            number += 1
        return f"O{number:03d}"


    # ---------------------------------------------------------------
    # GUI
    # ---------------------------------------------------------------
    class OrderApp:
        def __init__(self, window):
            self.window = window
            self.window.title("Laundry Order Management")
            self.window.geometry("1100x700")
            self.window.resizable(True, True)
            try:
                self.window.state("zoomed")
            except tk.TclError:
                pass
            self.window.configure(bg="#0F172A")

            # Shared dashboard-style header (same palette and typography as Main / Module 1).
            self.window.grid_columnconfigure(0, weight=1)
            self.window.grid_columnconfigure(1, weight=0)
            self.window.grid_rowconfigure(1, weight=1)
            header = tk.Frame(self.window, bg="#0F172A")
            header.grid(row=0, column=0, columnspan=2, sticky="ew", padx=24, pady=(18, 10))
            title_area = tk.Frame(header, bg="#0F172A")
            title_area.pack(side="left", fill="x", expand=True)
            tk.Label(title_area, text="LAUNDRY SERVICE", font=("Arial", 20, "bold"),
                     bg="#0F172A", fg="#F8FAFC").pack(anchor="w")
            tk.Label(title_area, text="Order Management Dashboard", font=("Arial", 10),
                     bg="#0F172A", fg="#94A3B8").pack(anchor="w", pady=(3, 0))
            # Shared Module 4 GUI theme for ttk widgets.
            style = ttk.Style(self.window)
            style.theme_use("clam")
            style.configure("TFrame", background="#0F172A")
            style.configure("TLabelframe", background="#1E293B", foreground="#F8FAFC",
                            bordercolor="#475569")
            style.configure("TLabelframe.Label", background="#1E293B",
                            foreground="#F8FAFC", font=("Arial", 10, "bold"))
            style.configure("TLabel", background="#1E293B", foreground="#F8FAFC",
                            font=("Arial", 10))
            style.configure("TEntry", fieldbackground="#0F172A", foreground="#F8FAFC",
                            insertcolor="#F8FAFC")
            style.configure("TCombobox", fieldbackground="#0F172A", foreground="#F8FAFC",
                            background="#334155", arrowcolor="#F8FAFC")
            style.map("TCombobox", fieldbackground=[("readonly", "#0F172A")],
                      foreground=[("readonly", "#F8FAFC")])
            style.configure("TCheckbutton", background="#1E293B", foreground="#F8FAFC")
            style.map("TCheckbutton", background=[("active", "#1E293B")],
                      foreground=[("active", "#F8FAFC")])
            style.configure("TButton", background="#2563EB", foreground="#FFFFFF",
                            padding=(10, 6), borderwidth=0, font=("Arial", 9, "bold"))
            style.map("TButton", background=[("active", "#1D4ED8")],
                      foreground=[("active", "#FFFFFF")])
            style.configure("Treeview", background="#1E293B", fieldbackground="#1E293B",
                            foreground="#F8FAFC", rowheight=27, bordercolor="#475569")
            style.configure("Treeview.Heading", background="#334155", foreground="#F8FAFC",
                            font=("Arial", 9, "bold"))
            style.map("Treeview", background=[("selected", "#2563EB")],
                      foreground=[("selected", "#FFFFFF")])

            self.orders = load_orders()
            self.customers = load_customers()
            self.service_vars = {s: tk.BooleanVar() for s in SERVICES}

            self.build_form()
            tk.Button(self.window, text="Back", command=lambda: return_to_dashboard(self.window),
                      font=("Arial", 10, "bold"), bg="#334155", fg="#FFFFFF",
                      activebackground="#475569", activeforeground="#FFFFFF",
                      relief="flat", padx=22, pady=8, cursor="hand2").grid(
                          row=2, column=0, columnspan=2, pady=(8, 18))
            self.clear_form()
            self.window.bind("<FocusIn>", self.refresh_shared_orders)

            if not self.customers:
                messagebox.showwarning("No Customers",
                                       "No registered customers found.\n"
                                       "Please register customers in Module 1 first.")

        # ----- layout -----
        def build_form(self):
            form = ttk.LabelFrame(self.window, text="Order Details", padding=30)
            form.grid(row=1, column=0, columnspan=2, padx=30, pady=20, sticky="n")

            ttk.Label(form, text="Order ID").grid(row=0, column=0, sticky="w", pady=12)
            self.id_entry = ttk.Entry(form, width=38)
            self.id_entry.grid(row=0, column=1, pady=12)

            ttk.Label(form, text="Customer").grid(row=1, column=0, sticky="w", pady=12)
            names = [f"{cid} - {name}" for cid, name in self.customers.items()]
            self.customer_box = ttk.Combobox(form, values=names, state="readonly", width=35)
            self.customer_box.grid(row=1, column=1, pady=12)
            self.customer_box.bind("<<ComboboxSelected>>", self.update_membership)
            self.member_label = ttk.Label(form, text="Select a customer")
            ttk.Label(form, text="Membership Status").grid(row=4, column=0, sticky="w", pady=12)
            self.member_label.grid(row=4, column=1, sticky="w", pady=12)

            ttk.Label(form, text="Weight (kg)").grid(row=2, column=0, sticky="w", pady=12)
            self.weight_entry = ttk.Entry(form, width=38)
            self.weight_entry.grid(row=2, column=1, pady=12)

            ttk.Label(form, text="Services").grid(row=3, column=0, sticky="nw", pady=12)
            service_frame = ttk.Frame(form)
            service_frame.grid(row=3, column=1, sticky="w")
            for service in SERVICES:
                ttk.Checkbutton(service_frame, text=service,
                                variable=self.service_vars[service]).pack(anchor="w")

            self.pay_button = ttk.Button(
                form, text="Payment Selection", command=self.open_payment, state="disabled", width=25
            )
            self.pay_button.grid(row=5, column=0, columnspan=2, pady=(12, 12))
            for service_var in self.service_vars.values():
                service_var.trace_add("write", self.update_pay_button_state)
            self.update_pay_button_state()

        def update_pay_button_state(self, *_):
            has_service = any(variable.get() for variable in self.service_vars.values())
            self.pay_button.config(state="normal" if has_service else "disabled")

        def refresh_shared_orders(self, event=None):
            """Reload the shared file when the window regains focus."""
            self.orders = load_orders()

        def select_order_by_id(self, order_id):
            """Pre-fill the form when Module 4 returns the user to this order."""
            order_id = str(order_id).strip().upper()
            self.refresh_shared_orders()
            order = self.orders.get(order_id)
            if order is None:
                return
            self.id_entry.delete(0, tk.END)
            self.id_entry.insert(0, order.record_id)
            customer_name = self.customers.get(order.customer_id, "Unknown")
            self.customer_box.set(f"{order.customer_id} - {customer_name}")
            self.weight_entry.delete(0, tk.END)
            self.weight_entry.insert(0, str(order.weight))
            for service in SERVICES:
                self.service_vars[service].set(service in order.services)
            self.update_membership()

        def open_payment(self):
            # Validate and save a new order before opening Module 4.
            self.refresh_shared_orders()
            try:
                order_id, customer_id, weight, services = self.read_form()
                if order_id in self.orders:
                    current_order = self.orders[order_id]
                    if (customer_id != current_order.customer_id
                            or services != current_order.services
                            or weight != current_order.weight):
                        raise ValueError("Order ID already exists. Please use a new ID.")
                else:
                    self.orders[order_id] = Order(order_id, customer_id, weight, services, "Pending")
                    try:
                        save_orders(self.orders)
                    except OSError:
                        del self.orders[order_id]
                        raise
            except ValueError as error:
                messagebox.showerror("Invalid Input", str(error))
                return
            except OSError as error:
                messagebox.showerror("File Error", f"Could not save orders.json: {error}")
                return
            try:
                subprocess.Popen(
                    [sys.executable, os.path.abspath(__file__), "--module", "module_4.py",
                     "--order-id", order_id, "--from-module2"],
                    cwd=BASE_DIR
                )
                self.window.destroy()
            except OSError as error:
                messagebox.showerror("Payment Launch Error", str(error))

        def update_membership(self, event=None):
            customer_id = self.customer_box.get().split(" - ")[0].strip().upper()
            if not customer_id:
                text = "Select a customer"
            else:
                try:
                    text = "Member (5% Discount)" if customer_id in load_member_ids() else "Non-Member"
                except OSError:
                    text = "Membership unavailable"
            self.member_label.config(text=text)

        def clear_form(self):
            self.id_entry.delete(0, tk.END)
            self.id_entry.insert(0, next_order_id(self.orders))
            self.customer_box.set("")
            self.update_membership()
            self.weight_entry.delete(0, tk.END)
            for var in self.service_vars.values():
                var.set(False)

        def read_form(self):
            """Read and validate the form. Raises ValueError if input is wrong."""
            order_id = format_order_id(self.id_entry.get())
            if self.customer_box.get() == "":
                raise ValueError("Please select a registered customer.")
            customer_id = self.customer_box.get().split(" - ")[0]
            try:
                weight = float(self.weight_entry.get())
            except ValueError:
                raise ValueError("Weight must be a number.")
            services = [s for s in SERVICES if self.service_vars[s].get()]
            if customer_id not in self.customers:
                raise ValueError("Please select a registered customer.")
            if not 0 < weight < float("inf"):
                raise ValueError("Weight must be a positive number.")
            if not services:
                raise ValueError("Please select at least one service.")
            return order_id, customer_id, weight, services

    if __name__ == "__main__":
        root = tk.Tk()
        app = OrderApp(root)
        if len(sys.argv) >= 5 and sys.argv[3] == "--edit-order":
            app.select_order_by_id(sys.argv[4])
        root.mainloop()

    raise SystemExit(0)

# =================================================================
# MODULE 3: laundry_tracking_module3.py-Lim Joe Hoong
# =================================================================
if __name__ == "__main__" and sys.argv[1:] == ["--module", 'laundry_tracking_module3.py']:
    # Module 3: Laundry Service Tracking
    # Uses the shared orders.json file created and maintained by Module 2.
    # Concepts: selection, loops, string processing, file processing, collections,
    # functions, encapsulation, inheritance, GUI, exception handling, comments, execution.

    import tkinter as tk
    from tkinter import messagebox, ttk
    import json
    import os


    # -------------------- Shared data from Module 2 --------------------
    # Module 3 uses the real orders created and saved by Module 2.
    # Order IDs are not hard-coded in this module.
    ORDERS_FILE = os.path.join(BASE_DIR, "orders.json")

    def load_shared_orders():
        """Load the shared order records saved by Module 2."""
        if not os.path.exists(ORDERS_FILE):
            return []
        try:
            with open(ORDERS_FILE, "r", encoding="utf-8") as file:
                records = json.load(file)
            if not isinstance(records, list):
                raise ValueError("Invalid orders.json format.")
            return [record for record in records if isinstance(record, dict)]
        except (OSError, json.JSONDecodeError, ValueError) as error:
            messagebox.showerror("File Error", f"Could not load orders.json:\n{error}")
            return []

    def save_shared_orders(orders):
        """Save tracking changes back to the same orders.json used by Module 2."""
        with open(ORDERS_FILE, "w", encoding="utf-8") as file:
            json.dump(orders, file, indent=4, ensure_ascii=False)


    # -------------------- Parent class (Inheritance) --------------------
    class TrackingBase:
        def __init__(self, orders):
            # Encapsulation: store shared orders in a private attribute.
            # The list reference is shared so status changes affect the group data.
            self.__orders = orders

        def get_orders(self):
            # Return shared list so this module can read/update the same order records.
            return self.__orders


    # -------------------- Child class (Inheritance) --------------------
    class LaundryTrackingApp(TrackingBase):
        def __init__(self, orders):
            super().__init__(orders)
            self.root = tk.Tk()
            self.root.title('Laundry Service - Order Tracking')
            self.root.geometry('1100x700')
            self.root.configure(bg='#0F172A')
            try:
                self.root.state('zoomed')
            except tk.TclError:
                pass
            sidebar = tk.Frame(self.root, bg='#1E293B', width=250)
            sidebar.pack(side='left', fill='y')
            sidebar.pack_propagate(False)
            tk.Label(sidebar, text='LAUNDRY SERVICE\nTRACKING', bg='#1E293B', fg='white', font=('Arial',16,'bold')).pack(pady=30)
            for text, action in [('Search Order', self.search_page), ('View Orders', self.view_page)]:
                self.button(sidebar, text, action).pack(fill='x', padx=12, pady=5)
            self.button(sidebar, 'Back', lambda: return_to_dashboard(self.root)).pack(side='bottom', fill='x', padx=12, pady=18)
            self.content = tk.Frame(self.root, bg='#0F172A', padx=28, pady=24)
            self.content.pack(fill='both', expand=True)
            style = ttk.Style(self.root)
            style.theme_use('clam')
            style.configure('Treeview', background='#1E293B', fieldbackground='#1E293B', foreground='white', rowheight=30)
            style.configure('Treeview.Heading', background='#334155', foreground='white')
            self.view_page()

        def button(self, parent, text, command):
            return tk.Button(parent, text=text, command=command, bg='#2563EB', fg='white', relief='flat', padx=16, pady=9, cursor='hand2')

        def page(self, title):
            for widget in self.content.winfo_children():
                widget.destroy()
            tk.Label(self.content, text=title, bg='#0F172A', fg='white', font=('Arial',24,'bold')).pack(anchor='w', pady=(0,20))

        def search_page(self):
            self.page('Search Order')
            form = tk.Frame(self.content, bg='#1E293B', padx=15, pady=15)
            form.pack(fill='x')
            tk.Label(form, text='Order ID', bg='#1E293B', fg='white').pack(side='left')
            entry = tk.Entry(form, font=('Arial',12))
            entry.pack(side='left', padx=12)
            def search():
                keyword = entry.get().strip().upper()
                if not keyword:
                    messagebox.showwarning('Search', 'Please enter an Order ID.')
                    return
                self.fill_table([o for o in load_shared_orders() if str(o.get('order_id','')).upper() == keyword])
                if not self.table.get_children():
                    messagebox.showinfo('Search', 'Order not found.')
            self.button(form, 'Search', search).pack(side='left')
            self.make_table()

        def view_page(self):
            self.page('View Orders')
            self.make_table()
            self.fill_table(load_shared_orders())
            self.button(self.content, 'Update Selected Order', self.edit_order).pack(anchor='w', pady=15)
            self.table.bind('<Double-1>', lambda event: self.edit_order())

        def make_table(self):
            columns = ('Order ID', 'Customer ID', 'Weight (kg)', 'Services', 'Status', 'Created')
            frame = tk.Frame(self.content, bg='#0F172A')
            frame.pack(fill='both', expand=True, pady=12)
            self.table = ttk.Treeview(frame, columns=columns, show='headings', selectmode='browse')
            for col in columns:
                self.table.heading(col, text=col)
                self.table.column(col, width=100, minwidth=65)
            scroll = ttk.Scrollbar(frame, orient='vertical', command=self.table.yview)
            self.table.configure(yscrollcommand=scroll.set)
            scroll.pack(side='right', fill='y')
            self.table.pack(fill='both', expand=True)

        def fill_table(self, orders):
            self.table.delete(*self.table.get_children())
            for order in orders:
                self.table.insert('', 'end', values=(order.get('order_id'), order.get('customer_id'), order.get('weight'), ', '.join(order.get('services', [])), order.get('status'), order.get('created','')))

        def edit_order(self):
            selected = self.table.selection()
            if not selected:
                messagebox.showwarning('Update', 'Please select an order first.')
                return
            order_id = str(self.table.item(selected[0], 'values')[0])
            orders = load_shared_orders()
            order = next((o for o in orders if o.get('order_id') == order_id), None)
            if order is None:
                messagebox.showerror('Update', 'Order not found.')
                return
            customers = []
            try:
                with open(os.path.join(BASE_DIR, 'customers.txt'), encoding='utf-8') as file:
                    customers = [line.strip().split(',')[0] for line in file if len(line.strip().split(',')) == 4]
            except OSError:
                pass
            self.page('Update Order - ' + order_id)
            card = tk.Frame(self.content, bg='#1E293B', padx=24, pady=20)
            card.pack(anchor='nw', fill='x')
            def label(text, row):
                tk.Label(card, text=text, bg='#1E293B', fg='white', font=('Arial',11)).grid(row=row, column=0, sticky='w', pady=10, padx=(0,20))
            label('Customer ID', 0)
            customer = ttk.Combobox(card, values=customers, state='readonly')
            customer.set(order.get('customer_id',''))
            customer.grid(row=0, column=1, sticky='w')
            label('Weight (kg)', 1)
            weight = tk.Entry(card)
            weight.insert(0, str(order.get('weight','')))
            weight.grid(row=1, column=1, sticky='w')
            label('Services', 2)
            service_vars = {}
            services = tk.Frame(card, bg='#1E293B')
            services.grid(row=2, column=1, sticky='w')
            for name in ('Washing','Drying','Ironing'):
                service_vars[name] = tk.BooleanVar(value=name in order.get('services', []))
                tk.Checkbutton(services, text=name, variable=service_vars[name], bg='#1E293B', fg='white', selectcolor='#0F172A', activebackground='#1E293B', activeforeground='white').pack(anchor='w')
            label('Status', 3)
            status = ttk.Combobox(card, values=('Pending','Completed'), state='readonly')
            status.set(order.get('status','Pending'))
            status.grid(row=3, column=1, sticky='w')
            # Paid orders may change tracking status, but not billed details.
            try:
                with open(os.path.join(BASE_DIR, 'payment_records.json'), encoding='utf-8') as file:
                    paid = any(p.get('order_id') == order_id for p in json.load(file))
            except FileNotFoundError:
                paid = False
            except (OSError, ValueError, TypeError, AttributeError):
                paid = True
            if paid:
                customer.configure(state='disabled')
                weight.configure(state='disabled')
                for widget in services.winfo_children():
                    widget.configure(state='disabled')
                tk.Label(card, text='Paid order: only Status can be updated.', bg='#1E293B', fg='#94A3B8').grid(row=4, column=0, columnspan=2, sticky='w')
            def save():
                import math
                if not paid:
                    try:
                        kg = float(weight.get())
                        chosen = [name for name, var in service_vars.items() if var.get()]
                        if not math.isfinite(kg) or kg <= 0 or not chosen or customer.get() not in customers:
                            raise ValueError()
                    except ValueError:
                        messagebox.showerror('Invalid Input', 'Choose a registered customer, positive weight and at least one service.')
                        return
                    order.update(customer_id=customer.get(), weight=kg, services=chosen)
                order['status'] = status.get()
                try:
                    save_shared_orders(orders)
                except OSError as error:
                    messagebox.showerror('File Error', str(error))
                    return
                messagebox.showinfo('Success', 'Order updated successfully.')
                self.view_page()
            self.button(card, 'Update', save).grid(row=5, column=0, pady=15, sticky='w')
            self.button(card, 'Cancel', self.view_page).grid(row=5, column=1, pady=15, sticky='w')

    # -------------------- Execution --------------------
    def main():
        try:
            app = LaundryTrackingApp(load_shared_orders())
            app.root.mainloop()
        except tk.TclError as error:
            print("GUI could not start:", error)


    if __name__ == "__main__":
        main()

    raise SystemExit(0)

# =================================================================
# MODULE 4: module_4.py-Teo Yee Jay-260WMD2479
# =================================================================
if __name__ == "__main__" and sys.argv[1:3] == ["--module", 'module_4.py']:
    import tkinter as tk
    import json
    import os
    from datetime import datetime
    from tkinter import messagebox

    module_args = sys.argv[3:]
    selected_order_id = ""
    if "--order-id" in module_args:
        try:
            selected_order_id = module_args[module_args.index("--order-id") + 1]
        except IndexError:
            selected_order_id = ""
    launched_from_module2 = "--from-module2" in module_args

    # GUI Colour Settings
    BG_COLOR = "#0F172A"
    CARD_COLOR = "#1E293B"
    TEXT_COLOR = "#F8FAFC"
    MUTED_COLOR = "#94A3B8"
    BLUE_COLOR = "#2563EB"
    SUCCESS_COLOR = "#22C55E"
    ERROR_COLOR = "#EF4444"

    # ==========================================
    # 1. Payment Calculator - Core Logic
    # ==========================================

    class PaymentCalculator:

        def __init__(self):
            self.__service_rates = {
                "Washing": 2.00,
                "Drying": 1.00,
                "Ironing": 1.50
            }

            # Read the same order file created and maintained by Module 2.
            self.__orders_file = os.path.join(BASE_DIR, "orders.json")
            self.__file_name = os.path.join(BASE_DIR, "payment_records.json")

        def load_orders(self):
            """Load the latest orders from Module 2's shared orders.json file."""
            if not os.path.exists(self.__orders_file):
                return {}

            try:
                with open(self.__orders_file, "r", encoding="utf-8") as file:
                    saved_orders = json.load(file)
            except json.JSONDecodeError:
                raise ValueError("orders.json is damaged or has an invalid format.")
            except OSError as error:
                raise ValueError(f"Unable to read orders.json: {error}")

            if not isinstance(saved_orders, list):
                raise ValueError("Invalid orders.json format.")

            orders = {}
            for order in saved_orders:
                if not isinstance(order, dict):
                    continue
                order_id = str(order.get("order_id", "")).strip().upper()
                if order_id:
                    orders[order_id] = order
            return orders

        def update_shared_order_details(self, order_id, weight, services):
            """Update weight/services in Module 2's orders.json, preserving other fields."""
            if not os.path.exists(self.__orders_file):
                raise ValueError("orders.json was not found. Create the order in Module 2 first.")

            try:
                with open(self.__orders_file, "r", encoding="utf-8") as file:
                    saved_orders = json.load(file)
            except json.JSONDecodeError:
                raise ValueError("orders.json is damaged or has an invalid format.")
            except OSError as error:
                raise ValueError(f"Unable to read orders.json: {error}")

            if not isinstance(saved_orders, list):
                raise ValueError("Invalid orders.json format.")

            target = None
            for saved_order in saved_orders:
                if (isinstance(saved_order, dict)
                        and str(saved_order.get("order_id", "")).strip().upper() == order_id):
                    target = saved_order
                    break

            if target is None:
                raise KeyError("Order ID not found in orders.json.")

            target["weight"] = weight
            target["services"] = list(services)

            try:
                with open(self.__orders_file, "w", encoding="utf-8") as file:
                    json.dump(saved_orders, file, indent=4, ensure_ascii=False)
            except OSError as error:
                raise ValueError(f"Unable to update orders.json: {error}")

        def mark_order_completed(self, order_id):
            """Set the shared Module 2/3 order status to Completed after payment."""
            if not os.path.exists(self.__orders_file):
                raise ValueError("orders.json was not found.")
            with open(self.__orders_file, "r", encoding="utf-8") as file:
                orders = json.load(file)
            if not isinstance(orders, list):
                raise ValueError("Invalid orders.json format.")
            matched = False
            for order in orders:
                if str(order.get("order_id", "")).strip().upper() == order_id:
                    order["status"] = "Completed"
                    matched = True
                    break
            if not matched:
                raise KeyError("Order ID not found in orders.json.")
            with open(self.__orders_file, "w", encoding="utf-8") as file:
                json.dump(orders, file, indent=4, ensure_ascii=False)

        def save_updated_records(self, records):
            with open(self.__file_name, "w") as file:
                json.dump(records, file, indent=4)

        def get_service_rate(self, service):
            return self.__service_rates[service]

        # Calculate payment
        def calculate_payment(self, order_id):

            order_id = order_id.strip().upper()

            if not order_id:
                raise ValueError("Order ID cannot be empty.")

            # Follow Module 2's format: O followed by one or more digits.
            if (len(order_id) < 2
                    or not order_id.startswith("O")
                    or not order_id[1:].isdigit()):
                raise ValueError("Order ID invalid.")

            # Refresh from orders.json every time so new/updated Module 2
            # orders are available without maintaining a second order list.
            self.__orders = self.load_orders()
            if order_id not in self.__orders:
                raise KeyError("Order ID not found.")

            order = self.__orders[order_id]

            try:
                weight = float(order["weight"])
                services = order["services"]
            except (KeyError, TypeError, ValueError):
                raise ValueError("The selected order has incomplete order details.")

            if weight <= 0 or not isinstance(services, list) or not services:
                raise ValueError("The selected order has invalid weight or services.")

            total_amount = 0
            service_charges = []

            for service in services:

                if service not in self.__service_rates:
                    raise ValueError("Invalid service found.")

                charge = self.__service_rates[service] * weight

                total_amount += charge

                service_charges.append({
                    "service": service,
                    "charge": charge
                })

            return order_id, weight, service_charges, total_amount

        # Load payment records from JSON
        def load_payment_records(self):

            if not os.path.exists(self.__file_name):
                return []

            try:
                with open(self.__file_name, "r") as file:
                    records = json.load(file)

            except json.JSONDecodeError:
                raise ValueError("Payment records file is corrupted.")

            if not isinstance(records, list):
                raise ValueError("Invalid payment records format.")

            # Reconcile older payment snapshots with the latest shared order data.
            # This prevents Module 4 history from showing a different KG/services
            # after the order was changed in Module 2 or Module 4.
            shared_orders = self.load_orders()
            changed = False
            for record in records:
                if not isinstance(record, dict):
                    continue
                order_id = str(record.get("order_id", "")).strip().upper()
                order = shared_orders.get(order_id)
                if not order:
                    continue
                try:
                    weight = float(order["weight"])
                    services = order["services"]
                    if weight <= 0 or not isinstance(services, list) or not services:
                        continue
                    charges = []
                    subtotal = 0.0
                    for service in services:
                        if service not in self.__service_rates:
                            raise ValueError("Invalid service found in orders.json.")
                        charge = self.__service_rates[service] * weight
                        subtotal += charge
                        charges.append({"service": service, "charge": charge})
                    # New receipt records include tax; legacy records remain subtotal-only.
                    has_tax = "service_tax" in record or "tax_rate" in record
                    tax_rate = float(record.get("tax_rate", 0.06)) if has_tax else 0.0
                    discount = round(subtotal * float(record.get("discount_rate", 0)), 2)
                    tax_amount = round((subtotal - discount) * tax_rate, 2)
                    payment_total = round(subtotal - discount + tax_amount, 2)
                except (KeyError, TypeError, ValueError):
                    continue

                if (record.get("weight") != weight
                        or record.get("services") != charges
                        or record.get("service_subtotal") != round(subtotal, 2)
                        or record.get("service_tax", 0) != tax_amount
                        or record.get("total_payment") != payment_total):
                    record["weight"] = weight
                    record["services"] = charges
                    record["service_subtotal"] = round(subtotal, 2)
                    if has_tax:
                        record["service_tax"] = tax_amount
                        record["tax_rate"] = tax_rate
                    if "discount_rate" in record:
                        record["member_discount"] = discount
                    record["total_payment"] = payment_total
                    changed = True

            if changed:
                with open(self.__file_name, "w", encoding="utf-8") as file:
                    json.dump(records, file, indent=4)

            return records

        # Save payment record into JSON
        def save_payment_record(self, record):

            records = self.load_payment_records()

            index = 0

            while index < len(records):
                existing_record = records[index]

                if existing_record.get("order_id") == record["order_id"]:
                    raise ValueError("Payment record already exists.")

                index += 1

            records.append(record)

            with open(self.__file_name, "w", encoding="utf-8") as file:
                json.dump(records, file, indent=4, ensure_ascii=False)

        def remove_payment_record(self, order_id):
            """Rollback a newly saved record if updating order status fails."""
            records = self.load_payment_records()
            records = [record for record in records
                       if str(record.get("order_id", "")).upper() != order_id]
            with open(self.__file_name, "w", encoding="utf-8") as file:
                json.dump(records, file, indent=4, ensure_ascii=False)


    # ==========================================
    # 2. Payment Calculator GUI - User Interface
    # ==========================================

    class PaymentCalculatorGUI(tk.Frame):
        TAX_RATE = 0.06

        def __init__(self, root, order_id="", from_module2=False):
            root.configure(bg=BG_COLOR)
            super().__init__(root, padx=34, pady=28, bg=BG_COLOR)
            self.root = root
            self.order_id = str(order_id).strip().upper()
            self.from_module2 = from_module2
            self.calculator = PaymentCalculator()
            self.order_data = None
            self.subtotal = 0.0
            self.tax = 0.0
            self.total = 0.0
            self.root.title("Laundry Service - Payment")
            self.root.geometry("900x690")
            self.root.resizable(False, False)
            try:
                self.root.state("zoomed")
            except tk.TclError:
                pass
            self.pack(fill="both", expand=True)

            header = tk.Frame(self, bg=BG_COLOR)
            header.pack(fill="x", pady=(0, 22))
            tk.Label(header, text="LAUNDRY SERVICE", font=("Arial", 22, "bold"),
                     bg=BG_COLOR, fg=TEXT_COLOR).pack(anchor="w")
            tk.Label(header, text="Payment Page", font=("Arial", 11),
                     bg=BG_COLOR, fg=MUTED_COLOR).pack(anchor="w", pady=(4, 0))

            self.content_card = tk.Frame(self, bg=CARD_COLOR, padx=28, pady=24,
                                        highlightthickness=1, highlightbackground="#475569")
            self.content_card.pack(fill="both", expand=True)
            self.page_title = tk.Label(self.content_card, text="Order Details",
                                      font=("Arial", 17, "bold"), bg=CARD_COLOR,
                                      fg=TEXT_COLOR)
            self.page_title.pack(anchor="w", pady=(0, 18))
            self.details_label = tk.Label(self.content_card, text="Loading order details...",
                                         font=("Arial", 12), bg=CARD_COLOR,
                                         fg=TEXT_COLOR, justify="left", anchor="w")
            self.details_label.pack(fill="x", anchor="w")
            self.status_label = tk.Label(self.content_card, text="",
                                        font=("Arial", 11, "bold"), bg=CARD_COLOR,
                                        fg=SUCCESS_COLOR, justify="left", anchor="w")
            self.status_label.pack(fill="x", pady=(14, 0))

            self.button_area = tk.Frame(self.content_card, bg=CARD_COLOR)
            self.button_area.pack(side="bottom", fill="x", pady=(24, 0))
            self.pay_button = tk.Button(
                self.button_area, text="Pay", command=self.pay,
                font=("Arial", 11, "bold"), bg=BLUE_COLOR, fg="white",
                activebackground="#1D4ED8", activeforeground="white",
                relief="flat", padx=28, pady=11, cursor="hand2"
            )
            self.pay_button.pack(side="left", padx=(0, 10))
            self.update_order_button = tk.Button(
                self.button_area, text="Edit Order", command=self.update_order,
                font=("Arial", 11, "bold"), bg="#334155", fg="white",
                activebackground="#475569", activeforeground="white",
                relief="flat", padx=20, pady=11, cursor="hand2"
            )
            self.update_order_button.pack(side="left", padx=10)
            self.back_button = tk.Button(
                self.button_area, text="Back", command=lambda: return_to_dashboard(self.root),
                font=("Arial", 11, "bold"), bg="#334155", fg="white",
                activebackground="#475569", activeforeground="white",
                relief="flat", padx=20, pady=11, cursor="hand2"
            )
            self.back_button.pack(side="right")

            if self.order_id:
                self.load_order_details()
            else:
                self.details_label.config(
                    text="Select Edit Order to choose an existing pending order."
                )
                self.pay_button.config(state="disabled")

        def get_customer_name(self, customer_id):
            customer_file = os.path.join(BASE_DIR, "customers.txt")
            try:
                with open(customer_file, "r", encoding="utf-8") as file:
                    for line in file:
                        parts = line.strip().split(",")
                        if len(parts) == 4 and parts[0].strip() == str(customer_id).strip():
                            return parts[1].strip()
            except OSError:
                pass
            return str(customer_id or "N/A")

        def load_order_details(self):
            self.order_data = None
            self.pay_button.config(state="disabled", text="Pay")
            self.status_label.config(text="")
            try:
                order_id, weight, service_charges, subtotal = self.calculator.calculate_payment(
                    self.order_id
                )
                orders = self.calculator.load_orders()
                order = orders[order_id]
                discount_rate = 0.05 if str(order.get("customer_id", "")).strip().upper() in load_member_ids() else 0.0
                discount = round(float(subtotal) * discount_rate, 2)
                self.order_data = {
                    "order_id": order_id,
                    "customer_id": order.get("customer_id", "N/A"),
                    "customer_name": self.get_customer_name(order.get("customer_id", "N/A")),
                    "weight": weight,
                    "services": service_charges,
                    "service_subtotal": round(float(subtotal), 2),
                    "discount_rate": discount_rate,
                    "member_discount": discount,
                    "service_tax": round((float(subtotal) - discount) * self.TAX_RATE, 2),
                    "tax_rate": self.TAX_RATE,
                }
                self.subtotal = self.order_data["service_subtotal"]
                self.tax = self.order_data["service_tax"]
                self.total = round(self.subtotal - discount + self.tax, 2)
                self.order_data["total_payment"] = self.total
                self.show_order_details()

                existing = self.calculator.load_payment_records()
                for record in existing:
                    if str(record.get("order_id", "")).upper() == self.order_id:
                        self.pay_button.config(state="disabled")
                        self.status_label.config(
                            text="This order already has a payment record. Duplicate payment is disabled.",
                            fg=ERROR_COLOR
                        )
                        return
                if str(order.get("status", "")).strip().lower() != "pending":
                    self.status_label.config(text="Only pending orders can be paid.", fg=ERROR_COLOR)
                    return
                self.pay_button.config(state="normal")
            except (ValueError, KeyError, OSError, TypeError) as error:
                self.details_label.config(text=f"Unable to load order: {error}")
                self.pay_button.config(state="disabled")

        def show_order_details(self):
            services_text = "\n".join(
                f"   • {item['service']}: RM {float(item['charge']):.2f}"
                for item in self.order_data["services"]
            )
            self.details_label.config(
                text=(
                    f"Order ID:  {self.order_data['order_id']}\n"
                    f"Customer:  {self.order_data['customer_name']} "
                    f"({self.order_data['customer_id']})\n"
                    f"Weight:  {self.order_data['weight']:.2f} kg\n\n"
                    f"Selected Services:\n{services_text}\n\n"
                    f"Service Subtotal:  RM {self.subtotal:.2f}\n"
                    f"Member Discount:  RM {self.order_data['member_discount']:.2f}\n"
                    f"Service Tax (6%):  RM {self.tax:.2f}\n"
                    f"Total Amount:  RM {self.total:.2f}"
                )
            )

        def pay(self):
            if not self.order_data:
                return
            confirm = messagebox.askyesno(
                "Confirm Payment",
                f"Confirm payment of RM {self.total:.2f} for order {self.order_id}?"
            )
            if not confirm:
                return

            now = datetime.now()
            receipt_number = "R" + now.strftime("%Y%m%d%H%M%S") + self.order_id[1:]
            record = dict(self.order_data)
            record.update({
                "receipt_number": receipt_number,
                "payment_date": now.strftime("%Y-%m-%d %H:%M:%S"),
                "payment_status": "PAID",
            })
            record_saved = False
            try:
                self.calculator.save_payment_record(record)
                record_saved = True
                self.calculator.mark_order_completed(self.order_id)
            except (ValueError, KeyError, OSError, json.JSONDecodeError) as error:
                if record_saved:
                    try:
                        self.calculator.remove_payment_record(self.order_id)
                    except (OSError, ValueError, json.JSONDecodeError):
                        pass
                messagebox.showerror("Payment Error", str(error))
                return
            self.show_receipt(record)

        def show_receipt(self, record):
            self.page_title.config(text="Payment Receipt")
            services_text = "\n".join(
                f"   • {item['service']}: RM {float(item['charge']):.2f}"
                for item in record.get("services", [])
            )
            self.details_label.config(
                text=(
                    f"Receipt Number:  {record['receipt_number']}\n"
                    f"Payment Date:  {record['payment_date']}\n"
                    f"Payment Status:  {record['payment_status']}\n\n"
                    f"Order ID:  {record['order_id']}\n"
                    f"Customer:  {record['customer_name']} ({record['customer_id']})\n"
                    f"Weight:  {float(record['weight']):.2f} kg\n\n"
                    f"Services:\n{services_text}\n\n"
                    f"Service Subtotal:  RM {float(record['service_subtotal']):.2f}\n"
                    f"Member Discount:  RM {float(record.get('member_discount', 0)):.2f}\n"
                    f"Service Tax (6%):  RM {float(record['service_tax']):.2f}\n"
                    f"Total Paid:  RM {float(record['total_payment']):.2f}"
                )
            )
            self.status_label.config(
                text="Thank you! Your payment has been successfully completed.",
                fg=SUCCESS_COLOR
            )
            self.pay_button.config(state="disabled", text="Paid")
            self.update_order_button.config(state="disabled")

        def update_order(self):
            # Choose an existing unpaid order without creating a new order.
            from tkinter import ttk
            try:
                orders = self.calculator.load_orders()
                paid_ids = {str(record.get("order_id", "")).strip().upper()
                            for record in self.calculator.load_payment_records()}
                pending = [oid for oid, order in orders.items()
                           if str(order.get("status", "")).strip().lower() == "pending"
                           and oid not in paid_ids]
            except (OSError, ValueError, TypeError) as error:
                messagebox.showerror("Order Error", str(error))
                return
            if not pending:
                messagebox.showinfo("Pending Orders", "No unpaid pending orders available.")
                return

            dialog = tk.Toplevel(self.root)
            dialog.title("Select Pending Order")
            dialog.configure(bg=CARD_COLOR, padx=24, pady=24)
            dialog.transient(self.root)
            dialog.grab_set()
            tk.Label(dialog, text="Select a pending order", bg=CARD_COLOR,
                     fg=TEXT_COLOR, font=("Arial", 14, "bold")).pack(anchor="w")
            choices = [f"{oid} - {self.get_customer_name(orders[oid].get('customer_id'))}"
                       for oid in pending]
            selection = ttk.Combobox(dialog, values=choices, state="readonly", width=38)
            selection.pack(fill="x", pady=16)
            selection.current(pending.index(self.order_id) if self.order_id in pending else 0)

            def select_order():
                index = selection.current()
                if index < 0:
                    return
                self.order_id = pending[index]
                dialog.destroy()
                self.page_title.config(text="Order Details")
                self.load_order_details()
                if messagebox.askyesno("Edit Order", "Would you like to make any changes to this order?", parent=self.root):
                    self.edit_selected_order()

            tk.Button(dialog, text="Select Order", command=select_order,
                      bg=BLUE_COLOR, fg="white", relief="flat", padx=20, pady=9).pack(fill="x")
            tk.Button(dialog, text="Cancel", command=dialog.destroy,
                      bg="#334155", fg="white", relief="flat", pady=8).pack(fill="x", pady=(8, 0))


        def edit_selected_order(self):
            from tkinter import ttk
            import math
            order_id = self.order_id
            try:
                order = self.calculator.load_orders()[order_id]
                with open(os.path.join(BASE_DIR, "customers.txt"), encoding="utf-8") as file:
                    customers = [parts[0].strip() for line in file
                                 if len(parts := line.strip().split(",")) == 4]
            except (OSError, ValueError, KeyError) as error:
                messagebox.showerror("Order Error", str(error), parent=self.root)
                return
            dialog = tk.Toplevel(self.root)
            dialog.title("Edit Order - " + order_id)
            dialog.configure(bg=CARD_COLOR, padx=24, pady=24)
            dialog.transient(self.root)
            dialog.grab_set()
            def label(text):
                tk.Label(dialog, text=text, bg=CARD_COLOR, fg=TEXT_COLOR).pack(anchor="w", pady=(10, 4))
            label("Order ID: " + order_id)
            label("Customer ID")
            customer = ttk.Combobox(dialog, values=customers, state="readonly", width=32)
            customer.set(order.get("customer_id", ""))
            customer.pack(fill="x")
            label("Weight (kg)")
            weight = tk.Entry(dialog, bg=BG_COLOR, fg=TEXT_COLOR, insertbackground=TEXT_COLOR)
            weight.insert(0, str(order.get("weight", "")))
            weight.pack(fill="x")
            label("Services")
            services = {}
            for name in ("Washing", "Drying", "Ironing"):
                services[name] = tk.BooleanVar(value=name in order.get("services", []))
                tk.Checkbutton(dialog, text=name, variable=services[name], bg=CARD_COLOR,
                               fg=TEXT_COLOR, selectcolor=BG_COLOR, activebackground=CARD_COLOR,
                               activeforeground=TEXT_COLOR).pack(anchor="w")

            def save():
                try:
                    kg = float(weight.get())
                    chosen = [name for name, var in services.items() if var.get()]
                    if not math.isfinite(kg) or kg <= 0 or not chosen or customer.get() not in customers:
                        raise ValueError("Choose a registered customer, positive weight and at least one service.")
                    paid = any(str(record.get("order_id", "")).strip().upper() == order_id
                               for record in self.calculator.load_payment_records())
                    path = os.path.join(BASE_DIR, "orders.json")
                    with open(path, encoding="utf-8") as file:
                        records = json.load(file)
                    current = next((item for item in records if str(item.get("order_id", "")).strip().upper() == order_id), None)
                    if paid or current is None or str(current.get("status", "")).lower() != "pending":
                        raise ValueError("Only unpaid pending orders can be edited.")
                    current.update(customer_id=customer.get(), weight=kg, services=chosen)
                    with open(path + ".tmp", "w", encoding="utf-8") as file:
                        json.dump(records, file, indent=4, ensure_ascii=False)
                    os.replace(path + ".tmp", path)
                except (OSError, ValueError, TypeError, KeyError) as error:
                    messagebox.showerror("Update Error", str(error), parent=dialog)
                    return
                dialog.destroy()
                self.load_order_details()

            tk.Button(dialog, text="Save Changes", command=save, bg=BLUE_COLOR,
                      fg="white", relief="flat", pady=9).pack(fill="x", pady=(18, 8))
            tk.Button(dialog, text="Cancel", command=dialog.destroy, bg="#334155",
                      fg="white", relief="flat", pady=8).pack(fill="x")


    def main():

        root = tk.Tk()

        app = PaymentCalculatorGUI(
            root,
            selected_order_id,
            launched_from_module2
        )

        root.mainloop()


    main()

    raise SystemExit(0)

#===========================================================
# MODULE 5: REPORTING AND MAIN MENU-Lim Yi Sheng-260WMD2535
#===========================================================
import os
import sys
import subprocess
import json
import tkinter as tk
from tkinter import messagebox

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODULES = [
    ("Module 1  |  Customer Management", "module1.py"),
    ("Module 2  |  Laundry Order Management", "module2.py"),
    ("Module 3  |  Laundry Service Tracking", "laundry_tracking_module3.py"),
    ("Module 4  |  Payment Calculator", "module_4.py"),
]

# Exact palette from Module 4
BG_COLOR = "#0F172A"
CARD_COLOR = "#1E293B"
TEXT_COLOR = "#F8FAFC"
MUTED_COLOR = "#94A3B8"
BLUE_COLOR = "#2563EB"
SUCCESS_COLOR = "#22C55E"
ERROR_COLOR = "#EF4444"
BORDER_COLOR = "#475569"
ACTIVE_BLUE = "#1D4ED8"


def launch_module(filename, dashboard_root):
    try:
        subprocess.Popen(
            [sys.executable, os.path.abspath(__file__), "--module", filename],
            cwd=BASE_DIR
        )
        dashboard_root.destroy()
    except OSError as err:
        messagebox.showerror("Launch Error", str(err))


def open_reporting_module():
    # Read the saved data files
    def read_json(filename):
        path = os.path.join(BASE_DIR, filename)
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as file:
                return json.load(file)
        return []

    customers = 0
    try:
        path = os.path.join(BASE_DIR, 'customers.txt')
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as file:
                for line in file:
                    if line.strip() and len(line.strip().split(',')) == 4:
                        customers += 1
        orders = read_json('orders.json')
        payments = read_json('payment_records.json')
        pending = 0
        completed = 0
        revenue = 0
        for order in orders:
            status = str(order.get('status', 'Pending')).strip().lower()
            if status == 'pending':
                pending += 1
            elif status == 'completed':
                completed += 1
        for payment in payments:
            revenue += float(payment.get('total_payment', 0) or 0)
    except (OSError, ValueError, TypeError, AttributeError) as error:
        messagebox.showerror('Report Error', str(error))
        return

    total = len(orders)
    rate = 0
    if total > 0:
        rate = completed / total * 100

    # Display reporting inside the existing dashboard window.
    dashboard_widgets = [(widget, widget.pack_info()) for widget in root.pack_slaves()]
    for widget, options in dashboard_widgets:
        widget.pack_forget()
    root.title('Summary & Reporting')
    report = tk.Frame(root, bg=BG_COLOR)
    report.pack(fill='both', expand=True)

    def back_to_dashboard():
        report.destroy()
        root.title('Laundry Service Assistant')
        for widget, options in dashboard_widgets:
            widget.pack(**options)

    def heading(text):
        tk.Label(report, text=text, bg=BG_COLOR, fg=TEXT_COLOR,
                 font=('Arial', 15, 'bold')).pack(anchor='w', padx=20, pady=10)

    heading('SUMMARY & REPORTING')
    overview = tk.Frame(report, bg=BG_COLOR)
    overview.pack(fill='x', padx=20)
    summary_panel = tk.Frame(overview, bg=BG_COLOR)
    summary_panel.pack(side='left', fill='both', expand=True, padx=(0, 20))
    summary = [
        ('Total Registered Customers', customers),
        ('Total Orders', total),
        ('Pending Orders', pending),
        ('Completed Orders', completed),
        ('Total Revenue Recorded', f'RM {revenue:.2f}')
    ]
    for name, value in summary:
        row = tk.Frame(summary_panel, bg=BG_COLOR)
        row.pack(fill='x', pady=6)
        tk.Label(row, text=name, bg=BG_COLOR, fg=TEXT_COLOR, font=('Arial', 11)).pack(side='left')
        tk.Label(row, text=value, bg=BG_COLOR, fg=TEXT_COLOR, font=('Arial', 11, 'bold')).pack(side='right')

    # Pie chart using Tkinter Canvas (no additional library required).
    heading('OVER STATUS OVERVIEW')
    chart_panel = tk.Frame(report, bg=BG_COLOR)
    chart_panel.pack(fill='x', padx=20)
    chart = tk.Canvas(chart_panel, width=420, height=180, bg=BG_COLOR, highlightthickness=0)
    chart.pack()
    chart_total = completed + pending
    start = 90
    for name, count, color, y in [
        ('Total Completed Order', completed, TEXT_COLOR, 45),
        ('Total Pending', pending, MUTED_COLOR, 85)
    ]:
        if chart_total and count:
            extent = 360 * count / chart_total
            if count == chart_total:
                chart.create_oval(5, 5, 155, 155, fill=color, outline='')
            else:
                chart.create_arc(5, 5, 155, 155, start=start, extent=extent,
                                 fill=color, outline=BG_COLOR, width=2)
            start += extent
        chart.create_rectangle(175, y, 189, y + 14, fill=color, outline='')
        percent = 100 * count / chart_total if chart_total else 0
        chart.create_text(198, y + 7, text=f'{name}: {count} ({percent:.1f}%)',
                          fill=TEXT_COLOR, anchor='w')
    if not chart_total:
        chart.create_oval(5, 5, 155, 155, fill=CARD_COLOR, outline=BORDER_COLOR)
        chart.create_text(80, 80, text='No orders', fill=TEXT_COLOR)
    rate_text = f'{rate:.1f}%' if total else 'N/A'
    chart.create_text(5, 170, text='Order Completion Rate: ' + rate_text,
                      fill=TEXT_COLOR, anchor='w')

    # Display the latest ten payment records
    heading('RECENT HISTORY')
    history = tk.Frame(report, bg=BG_COLOR)
    history.pack(fill='both', expand=True, padx=20)
    for column, name in enumerate(['Order ID', 'Weight (kg)', 'Services', 'Total Payment']):
        tk.Label(history, text=name, bg=CARD_COLOR, fg=TEXT_COLOR,
                 font=('Arial', 10, 'bold')).grid(row=0, column=column, sticky='ew', padx=1)
        history.columnconfigure(column, weight=1)
    for row, payment in enumerate(payments[-10:][::-1], start=1):
        services = []
        for service in payment.get('services', []):
            services.append(str(service.get('service', '')))
        values = [payment.get('order_id', '-'), payment.get('weight', '-'),
                  ', '.join(services) or '-', f"RM {float(payment.get('total_payment', 0) or 0):.2f}"]
        for column, value in enumerate(values):
            tk.Label(history, text=value, bg=BG_COLOR, fg=TEXT_COLOR, wraplength=320,
                     font=('Arial', 10)).grid(row=row, column=column, sticky='ew', pady=2)
    if not payments:
        tk.Label(history, text='No payment records yet.', bg=BG_COLOR, fg=MUTED_COLOR).grid(
            row=1, column=0, columnspan=4, pady=10)

    tk.Button(report, text='Back', command=back_to_dashboard, bg='#334155',
              fg='white', activebackground='#475569', activeforeground='white',
              relief='flat', font=('Arial', 10, 'bold'), width=12, pady=7,
              cursor='hand2').pack(pady=15)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Laundry Service Assistant")
    root.geometry("1100x700")
    root.resizable(True, True)
    try:
        root.state("zoomed")
    except tk.TclError:
        pass
    root.configure(bg=BG_COLOR)
    sidebar = tk.Frame(root, bg=CARD_COLOR, width=250)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)
    tk.Label(sidebar, text="LAUNDRY SERVICE\nASSISTANT", font=("Arial", 17, "bold"), bg=CARD_COLOR, fg=TEXT_COLOR, justify="left").pack(anchor="w", padx=20, pady=(30, 35))
    content = tk.Frame(root, bg=BG_COLOR, padx=30, pady=28)
    content.pack(side="left", fill="both", expand=True)
    tk.Label(content, text="Dashboard", font=("Arial", 26, "bold"), bg=BG_COLOR, fg=TEXT_COLOR).pack(anchor="w")
    tk.Label(content, text="Manage your laundry service in one place", font=("Arial", 11), bg=BG_COLOR, fg=MUTED_COLOR).pack(anchor="w", pady=(5, 22))
    entries = [
        ("01", "Customer Management", "Register and manage customer records", lambda: launch_module("module1.py", root)),
        ("02", "Laundry Order Management", "Create and manage laundry orders", lambda: launch_module("module2.py", root)),
        ("03", "Laundry Service Tracking", "View laundry tracking and order status", lambda: launch_module("laundry_tracking_module3.py", root)),
        ("04", "Payment Calculator", "Calculate charges and manage payment records", lambda: launch_module("module_4.py", root)),
        ("05", "Summary & Reporting", "View customer, order and revenue statistics", open_reporting_module),
    ]
    for number, name, desc, action in entries:
        tk.Button(sidebar, text=number + "   " + name, command=action, bg=CARD_COLOR, fg=TEXT_COLOR, activebackground="#334155", activeforeground="white", font=("Arial", 10, "bold"), relief="flat", anchor="w", padx=14, pady=14, cursor="hand2").pack(fill="x", padx=8, pady=3)

    # Customer overview: read the current saved records.
    def count_registered_customers():
        count = 0
        try:
            with open(os.path.join(BASE_DIR, "customers.txt"), "r", encoding="utf-8") as file:
                for line in file:
                    if len(line.strip().split(",")) == 4:
                        count += 1
        except FileNotFoundError:
            return 0
        except (OSError, UnicodeError):
            return "N/A"
        return count

    def count_members():
        try:
            return len(load_member_ids())
        except (OSError, UnicodeError):
            return "N/A"

    tk.Label(content, text="Customer Overview", font=("Arial", 16, "bold"),
             bg=BG_COLOR, fg=TEXT_COLOR).pack(anchor="w", pady=(0, 15))
    overview = tk.Frame(content, bg=BG_COLOR)
    overview.pack(fill="x")
    overview.columnconfigure(0, weight=1, uniform="stats")
    overview.columnconfigure(1, weight=1, uniform="stats")

    member_count = count_members()
    statistics = [
        ("Total Members", member_count, "Membership data not available" if member_count == "N/A" else "Saved member records", "#93C5FD"),
        ("Registered Customers", count_registered_customers(), "Customers registered in Module 1", SUCCESS_COLOR),
    ]
    for column, (name, value, description, color) in enumerate(statistics):
        card = tk.Frame(overview, bg=CARD_COLOR, padx=22, pady=24,
                        highlightthickness=1, highlightbackground=BORDER_COLOR)
        card.grid(row=0, column=column, sticky="nsew", padx=(0, 12) if column == 0 else (0, 0))
        tk.Label(card, text=name, font=("Arial", 14, "bold"),
                 bg=CARD_COLOR, fg=TEXT_COLOR).pack(anchor="w")
        tk.Label(card, text=value, font=("Arial", 38, "bold"),
                 bg=CARD_COLOR, fg=color).pack(anchor="w", pady=12)
        tk.Label(card, text=description, font=("Arial", 10), wraplength=260,
                 justify="left", bg=CARD_COLOR, fg=MUTED_COLOR).pack(anchor="w")

    tk.Button(sidebar, text="Exit", command=root.destroy, bg="#334155", fg="white", activebackground="#475569", activeforeground="white", relief="flat", padx=15, pady=12, cursor="hand2").pack(side="bottom", fill="x", padx=16, pady=22)
    root.mainloop()
