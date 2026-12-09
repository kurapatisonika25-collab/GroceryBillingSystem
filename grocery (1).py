import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# -------------------- PRODUCTS --------------------

products = {
    "Rice (1 kg)": 60,
    "Sugar (1 kg)": 50,
    "Wheat Flour (1 kg)": 55,
    "Milk (1 L)": 60,
    "Oil (1 L)": 140,
    "Biscuits": 30,
    "Tea Powder (250 g)": 90,
    "Soap": 40
}

bill_items = []
bill_number = 1001


# -------------------- FUNCTIONS --------------------

def update_total():

    subtotal = 0

    for item in bill_items:
        subtotal = subtotal + item["amount"]

    try:
        discount_percent = float(discount_entry.get())
    except ValueError:
        discount_percent = 0

    if discount_percent < 0:
        discount_percent = 0

    if discount_percent > 100:
        discount_percent = 100

    discount_amount = subtotal * discount_percent / 100

    amount_after_discount = subtotal - discount_amount

    # GST = 5%
    gst = amount_after_discount * 5 / 100

    total = amount_after_discount + gst

    subtotal_label.config(
        text=f"Subtotal: ₹{subtotal:.2f}"
    )

    discount_label.config(
        text=f"Discount: ₹{discount_amount:.2f}"
    )

    gst_label.config(
        text=f"GST (5%): ₹{gst:.2f}"
    )

    total_label.config(
        text=f"Total: ₹{total:.2f}"
    )

    return subtotal, discount_amount, gst, total


def add_item():

    item = item_combo.get()

    if item == "":
        messagebox.showwarning(
            "Warning",
            "Please select an item."
        )
        return

    try:
        quantity = int(quantity_entry.get())

        if quantity <= 0:
            raise ValueError

    except ValueError:
        messagebox.showwarning(
            "Warning",
            "Please enter a valid quantity."
        )
        return

    price = products[item]

    amount = price * quantity

    bill_items.append({
        "item": item,
        "quantity": quantity,
        "price": price,
        "amount": amount
    })

    bill_text.insert(
        tk.END,
        f"{item:<22}{quantity:<10}{price:<10.2f}{amount:<10.2f}\n"
    )

    quantity_entry.delete(0, tk.END)
    quantity_entry.insert(0, "1")

    update_total()


def clear_bill():

    bill_items.clear()

    bill_text.delete(
        "1.0",
        tk.END
    )

    bill_text.insert(
        tk.END,
        f"{'Item':<22}{'Quantity':<10}{'Price':<10}{'Amount':<10}\n"
    )

    bill_text.insert(
        tk.END,
        "-" * 55 + "\n"
    )

    customer_name_entry.delete(
        0,
        tk.END
    )

    mobile_entry.delete(
        0,
        tk.END
    )

    discount_entry.delete(
        0,
        tk.END
    )

    discount_entry.insert(
        0,
        "0"
    )

    item_combo.set("")

    quantity_entry.delete(
        0,
        tk.END
    )

    quantity_entry.insert(
        0,
        "1"
    )

    payment_combo.set("Cash")

    receipt_text.delete(
        "1.0",
        tk.END
    )

    update_total()


def generate_receipt():

    if len(bill_items) == 0:

        messagebox.showwarning(
            "Warning",
            "Please add at least one item."
        )

        return

    customer = customer_name_entry.get()

    if customer == "":
        customer = "Walk-in Customer"

    mobile = mobile_entry.get()

    if mobile == "":
        mobile = "N/A"

    payment = payment_combo.get()

    subtotal, discount_amount, gst, total = update_total()

    receipt_text.delete(
        "1.0",
        tk.END
    )

    receipt_text.insert(
        tk.END,
        "========================================\n"
    )

    receipt_text.insert(
        tk.END,
        "          GROCERY BILLING SYSTEM\n"
    )

    receipt_text.insert(
        tk.END,
        "========================================\n"
    )

    receipt_text.insert(
        tk.END,
        f"Bill No : {bill_number}\n"
    )

    receipt_text.insert(
        tk.END,
        f"Date    : {date_entry.get()}\n"
    )

    receipt_text.insert(
        tk.END,
        f"Customer: {customer}\n"
    )

    receipt_text.insert(
        tk.END,
        f"Mobile  : {mobile}\n"
    )

    receipt_text.insert(
        tk.END,
        "----------------------------------------\n"
    )

    receipt_text.insert(
        tk.END,
        "Item                 Qty   Price  Amount\n"
    )

    receipt_text.insert(
        tk.END,
        "----------------------------------------\n"
    )

    for item in bill_items:

        item_name = item["item"][:20]

        receipt_text.insert(
            tk.END,
            f"{item_name:<20} "
            f"{item['quantity']:<5} "
            f"{item['price']:<7.2f} "
            f"{item['amount']:<7.2f}\n"
        )

    receipt_text.insert(
        tk.END,
        "----------------------------------------\n"
    )

    receipt_text.insert(
        tk.END,
        f"Subtotal       : ₹{subtotal:.2f}\n"
    )

    receipt_text.insert(
        tk.END,
        f"Discount       : ₹{discount_amount:.2f}\n"
    )

    receipt_text.insert(
        tk.END,
        f"GST (5%)       : ₹{gst:.2f}\n"
    )

    receipt_text.insert(
        tk.END,
        f"TOTAL          : ₹{total:.2f}\n"
    )

    receipt_text.insert(
        tk.END,
        f"Payment Method : {payment}\n"
    )

    receipt_text.insert(
        tk.END,
        "========================================\n"
    )

    receipt_text.insert(
        tk.END,
        "          THANK YOU! VISIT AGAIN\n"
    )

    receipt_text.insert(
        tk.END,
        "========================================\n"
    )


def new_bill():

    global bill_number

    bill_number = bill_number + 1

    bill_no_label.config(
        text=f"Bill No: {bill_number}"
    )

    clear_bill()

    date_entry.delete(
        0,
        tk.END
    )

    date_entry.insert(
        0,
        datetime.now().strftime("%d-%m-%Y")
    )


# -------------------- MAIN WINDOW --------------------

root = tk.Tk()

root.title(
    "Grocery Billing System"
)

root.geometry(
    "1050x750"
)

root.configure(bg="#eef7f0")


# -------------------- COLOR THEME --------------------
PRIMARY = "#6C4AB6"       # Purple
PRIMARY_DARK = "#432A78"   # Deep purple
SECONDARY = "#00A896"      # Teal
ACCENT = "#FFB703"         # Warm yellow
DANGER = "#E63946"         # Red
BG = "#F4F1FA"             # Soft lavender
CARD = "#FFFFFF"           # White
TEXT = "#25213B"           # Dark navy-purple
MUTED = "#6B6680"
BORDER = "#DDD6F3"
NAVY = "#20203A"           # Header/navy


# -------------------- TITLE --------------------

title = tk.Label(
    root,
    text="🛒  GROCERY BILLING SYSTEM",
    font=("Arial", 25, "bold"),
    bg=NAVY,
    fg="white",
    padx=20,
    pady=12
)

title.pack(
    fill="x",
    pady=(0, 14)
)

accent_bar = tk.Frame(root, bg=SECONDARY, height=4)
accent_bar.pack(fill="x", padx=20, pady=(0, 10))


# -------------------- CUSTOMER DETAILS --------------------

customer_frame = tk.LabelFrame(
    root,
    text="Customer Details",
    font=("Arial", 12, "bold"),
    padx=10,
    pady=10,
    bg=CARD,
    fg=PRIMARY,
    bd=1,
    relief="solid",
    highlightbackground=BORDER,
    highlightcolor=BORDER,
    highlightthickness=1
)

customer_frame.pack(
    fill="x",
    padx=20
)


tk.Label(
    customer_frame,
    text="Customer Name:",
    bg=CARD,
    fg=TEXT
).grid(
    row=0,
    column=0,
    padx=5,
    pady=5
)


customer_name_entry = tk.Entry(
    customer_frame,
    width=25,
    bg="#FAF8FF",
    fg=TEXT,
    relief="solid",
    bd=1
)

customer_name_entry.grid(
    row=0,
    column=1,
    padx=5
)


tk.Label(
    customer_frame,
    text="Mobile Number:",
    bg=CARD,
    fg=TEXT
).grid(
    row=0,
    column=2,
    padx=5
)


mobile_entry = tk.Entry(
    customer_frame,
    width=20,
    bg="#FAF8FF",
    fg=TEXT,
    relief="solid",
    bd=1
)

mobile_entry.grid(
    row=0,
    column=3,
    padx=5
)


tk.Label(
    customer_frame,
    text="Date:",
    bg=CARD,
    fg=TEXT
).grid(
    row=0,
    column=4,
    padx=5
)


date_entry = tk.Entry(
    customer_frame,
    width=15,
    bg="#FAF8FF",
    fg=TEXT,
    relief="solid",
    bd=1
)

date_entry.grid(
    row=0,
    column=5,
    padx=5
)


date_entry.insert(
    0,
    datetime.now().strftime("%d-%m-%Y")
)


bill_no_label = tk.Label(
    customer_frame,
    text=f"Bill No: {bill_number}",
    font=("Arial", 11, "bold"),
    bg=PRIMARY,
    fg="white",
    padx=10,
    pady=4
)

bill_no_label.grid(
    row=0,
    column=6,
    padx=15
)


# -------------------- ADD ITEM --------------------

item_frame = tk.LabelFrame(
    root,
    text="Add Items",
    font=("Arial", 12, "bold"),
    padx=10,
    pady=10,
    bg=CARD,
    fg=PRIMARY,
    bd=1,
    relief="solid",
    highlightbackground=BORDER,
    highlightcolor=BORDER,
    highlightthickness=1
)

item_frame.pack(
    fill="x",
    padx=20,
    pady=10
)


tk.Label(
    item_frame,
    text="Select Item:",
    bg=CARD,
    fg=TEXT
).grid(
    row=0,
    column=0,
    padx=5
)


item_combo = ttk.Combobox(
    item_frame,
    values=list(products.keys()),
    state="readonly",
    width=25,
    style="Green.TCombobox"
)

item_combo.grid(
    row=0,
    column=1,
    padx=5
)


tk.Label(
    item_frame,
    text="Quantity:",
    bg=CARD,
    fg=TEXT
).grid(
    row=0,
    column=2,
    padx=5
)


quantity_entry = tk.Entry(
    item_frame,
    width=10,
    bg="#FAF8FF",
    fg=TEXT,
    relief="solid",
    bd=1
)

quantity_entry.grid(
    row=0,
    column=3,
    padx=5
)


quantity_entry.insert(
    0,
    "1"
)


tk.Button(
    item_frame,
    text="＋ Add Item",
    command=add_item,
    width=12,
    bg=PRIMARY,
    fg="white",
    activebackground=PRIMARY_DARK,
    activeforeground="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2"
).grid(
    row=0,
    column=4,
    padx=10
)


# -------------------- BILL --------------------

bill_frame = tk.LabelFrame(
    root,
    text="Bill",
    font=("Arial", 12, "bold"),
    padx=10,
    pady=10,
    bg=CARD,
    fg=PRIMARY,
    bd=1,
    relief="solid",
    highlightbackground=BORDER,
    highlightcolor=BORDER,
    highlightthickness=1
)

bill_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=5
)


bill_text = tk.Text(
    bill_frame,
    height=12,
    font=("Courier New", 10),
    bg="#FCFBFF",
    fg=TEXT,
    insertbackground=PRIMARY,
    relief="flat",
    bd=0,
    padx=10,
    pady=8
)

bill_text.pack(
    fill="both",
    expand=True
)


bill_text.insert(
    tk.END,
    f"{'Item':<22}{'Quantity':<10}{'Price':<10}{'Amount':<10}\n"
)

bill_text.insert(
    tk.END,
    "-" * 55 + "\n"
)


# -------------------- CALCULATION --------------------

calc_frame = tk.Frame(
    root,
    bg=BG
)

calc_frame.pack(
    fill="x",
    padx=20,
    pady=5
)


tk.Label(
    calc_frame,
    text="Discount (%):",
    bg=BG,
    fg=TEXT
).pack(
    side="left"
)


discount_entry = tk.Entry(
    calc_frame,
    width=8,
    bg="#FAF8FF",
    fg=TEXT,
    relief="solid",
    bd=1
)

discount_entry.pack(
    side="left",
    padx=5
)


discount_entry.insert(
    0,
    "0"
)


subtotal_label = tk.Label(
    calc_frame,
    text="Subtotal: ₹0.00",
    bg="#eef7f0"
)

subtotal_label.pack(
    side="left",
    padx=15
)


discount_label = tk.Label(
    calc_frame,
    text="Discount: ₹0.00",
    bg="#eef7f0"
)

discount_label.pack(
    side="left",
    padx=15
)


gst_label = tk.Label(
    calc_frame,
    text="GST (5%): ₹0.00",
    bg="#eef7f0"
)

gst_label.pack(
    side="left",
    padx=15
)


total_label = tk.Label(
    calc_frame,
    text="Total: ₹0.00",
    font=("Arial", 13, "bold"),
    bg=NAVY,
    fg="#FFFFFF",
    padx=14,
    pady=6
)

total_label.pack(
    side="right",
    padx=10
)


# -------------------- PAYMENT --------------------

payment_frame = tk.Frame(
    root,
    bg=BG
)

payment_frame.pack(
    fill="x",
    padx=20,
    pady=5
)


tk.Label(
    payment_frame,
    text="Payment Method:",
    bg=BG,
    fg=TEXT
).pack(
    side="left"
)


payment_combo = ttk.Combobox(
    payment_frame,
    values=["Cash", "UPI", "Card"],
    state="readonly",
    width=12,
    style="Green.TCombobox"
)

payment_combo.pack(
    side="left",
    padx=10
)


payment_combo.set(
    "Cash"
)


tk.Button(
    payment_frame,
    text="✕ Clear",
    command=clear_bill,
    width=12,
    bg=DANGER,
    fg="white",
    activebackground="#b71c1c",
    activeforeground="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2"
).pack(
    side="right",
    padx=5
)


tk.Button(
    payment_frame,
    text="✓ Generate Receipt",
    command=generate_receipt,
    width=16,
    bg=SECONDARY,
    fg="white",
    activebackground="#007F70",
    activeforeground="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2"
).pack(
    side="right",
    padx=5
)


tk.Button(
    payment_frame,
    text="＋ New Bill",
    command=new_bill,
    width=12,
    bg=ACCENT,
    fg=NAVY,
    activebackground="#E09A00",
    activeforeground="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2"
).pack(
    side="right",
    padx=5
)


# -------------------- FINAL RECEIPT --------------------

receipt_frame = tk.LabelFrame(
    root,
    text="Final Receipt",
    font=("Arial", 12, "bold"),
    padx=10,
    pady=10,
    bg=CARD,
    fg=PRIMARY,
    bd=1,
    relief="solid",
    highlightbackground=BORDER,
    highlightcolor=BORDER,
    highlightthickness=1
)

receipt_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)


receipt_text = tk.Text(
    receipt_frame,
    height=12,
    font=("Courier New", 10),
    bg="#FCFBFF",
    fg=TEXT,
    insertbackground=PRIMARY,
    relief="flat",
    bd=0,
    padx=10,
    pady=8
)

receipt_text.pack(
    fill="both",
    expand=True
)


# -------------------- START PROGRAM --------------------

root.mainloop()