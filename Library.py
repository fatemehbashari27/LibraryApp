import tkinter
from cProfile import label
from logging import root
from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

window = Tk()
window.title("Software Project")
window.geometry("800x800")
window.resizable(False, False)
window.config(bg="SeaGreen1")

conn = sqlite3.connect("fadak-Library.db")
cursor = conn.cursor()

def create_user():
    def save():
        nameE = entry_name.get()
        phoneE = entry_phone.get()
        if nameE and phoneE:
            cursor.execute("INSERT INTO Users (name , phone) VALUES (?,?)",
                           (nameE, phoneE))
            conn.commit()
            messagebox.showinfo("موفق", "کاربر با موفقیت اضافه شد")
            user_window.destroy()
        else:
            messagebox.showwarning("خطا", "لطفا همه فیلدها را پر کنید")

    user_window = Toplevel(window, height=300, width=400, bg='pink')
    user_window.pack_propagate(False)
    Label(user_window, text=" :نام", font=("Arial", 12), anchor="e", justify="right", bg='pink').pack(pady=20)
    entry_name = Entry(user_window)
    entry_name.pack(pady=20)
    Label(user_window, text=" :شماره تماس", font=("Arial", 12), anchor="e", justify="right", bg='pink').pack(pady=20)
    entry_phone = Entry(user_window)
    entry_phone.pack(pady=20)
    Button(user_window, text="ذخیره", command=save).pack(pady=20)


def signin():
    def searchDb():
        phoneE = entry_user_phone.get()
        if phoneE:
            cursor.execute("SELECT userID from Users WHERE phone=?", (phoneE,))
            result = cursor.fetchone()

            if result:
                messagebox.showinfo("موفق", "کاربر با موفقیت وارد شد")
                global userid
                userid = result[0]
                signin_user_window.place_forget()
            else:
                messagebox.showwarning("خطا", "کاربری با این شماره تلفن یافت نشد")

    signin_user_window = Frame(window, bg="pink", width=400, height=200)
    signin_user_window.pack_propagate(False)
    signin_user_window.place(x=200, y=200)

    Label(signin_user_window, text="شماره تلفن کاربر:", bg="pink").pack(pady=5)
    entry_user_phone = Entry(signin_user_window)
    entry_user_phone.pack(pady=5)

    Button(signin_user_window, text="ورود", command=searchDb).pack(pady=10)

    def cancel():
        signin_user_window.place_forget()

    Button(signin_user_window, text="پشیمان شدم", command=cancel).pack(pady=10)


def delete_user():
    def removeDb():
        phoneE = entry_user_phone.get()
        if phoneE:
            cursor.execute("DELETE from Users WHERE phone=?", (phoneE,))
            conn.commit()
            if cursor.rowcount == 0:
                messagebox.showwarning("خطا", "کاربری با این شماره تلفن یافت نشد")
            else:
                messagebox.showinfo("موفق", "کاربر با موفقیت حذف شد")
                delete_user_window.place_forget()

    delete_user_window = Frame(window, bg="pink", width=400, height=200)
    delete_user_window.pack_propagate(False)
    delete_user_window.place(x=200, y=200)

    Label(delete_user_window, text="شماره تلفن کاربر:",bg="pink").pack(pady=5)
    entry_user_phone = Entry(delete_user_window)
    entry_user_phone.pack(pady=5)

    Button(delete_user_window, text="حذف", command=removeDb).pack(pady=10)

    def cancel():
        delete_user_window.place_forget()

    Button(delete_user_window, text="پشیمان شدم", command=cancel).pack(pady=10)

def edit_user():
    def update_user():
        phone_id = entry_phone_id.get()
        name = entry_name.get()
        phone = entry_phone.get()
        if phone_id and name and phone:
            cursor.execute("UPDATE users SET name=?, phone=? WHERE phone=?", (name, phone, phone_id))
            conn.commit()
            if cursor.rowcount == 0:
                messagebox.showwarning("خطا", "کاربری با این شماره تلفن یافت نشد!")
            else:
                messagebox.showinfo("موفق", "کاربر با موفقیت ویرایش شد!")
                edit_user_window.destroy()
        else:
            messagebox.showwarning("خطا", "لطفا همه فیلدها را پر کنید!")

    edit_user_window = Toplevel(window, bg='pink')  # <== اینجا صورتی شد
    edit_user_window.title("ویرایش کاربر")
    edit_user_window.geometry("300x300")

    Label(edit_user_window, text="شماره تلفن کاربر", bg='pink').pack(pady=5)  # <== اینجا اضافه شد
    entry_phone_id = Entry(edit_user_window)
    entry_phone_id.pack(pady=5)

    Label(edit_user_window, text="نام جدید:", bg='pink').pack(pady=5)  # <== اینجا اضافه شد
    entry_name = Entry(edit_user_window)
    entry_name.pack(pady=5)

    Label(edit_user_window, text="شماره تماس جدید:", bg='pink').pack(pady=5)  # <== اینجا اضافه شد
    entry_phone = Entry(edit_user_window)
    entry_phone.pack(pady=5)

    Button(edit_user_window, text="ویرایش", command=update_user).pack(pady=10)


def show_users_list():
    """نمایش لیست تمام اعضا"""
    users_window = Toplevel(window,bg='pink')
    users_window.title("لیست اعضا")
    users_window.geometry("700x500")
    users_window.config(bg="lightblue")


    header_frame = Frame(users_window, bg="pink", height=40)
    header_frame.pack(fill=X, pady=(0, 10))

    Label(header_frame, text="لیست تمام اعضای کتابخانه",
          font=("Arial", 16, "bold"), fg="white", bg="navy").pack(pady=5)

    try:
        cursor.execute("SELECT userID, name, phone FROM Users ORDER BY name")
        users = cursor.fetchall()

        if not users:
            Label(users_window, text="هیچ عضوی در سیستم ثبت نشده است!",
                  font=("Arial", 14), fg="red", bg="pink").pack(pady=50)
            return


        columns = ('id', 'name', 'phone')
        tree = ttk.Treeview(users_window, columns=columns, show='headings', height=15)

        tree.heading('id', text="شناسه")
        tree.heading('name', text="نام عضو")
        tree.heading('phone', text="شماره تلفن")

        tree.column('id', width=80, anchor='center')
        tree.column('name', width=250, anchor='center')
        tree.column('phone', width=200, anchor='center')

        scrollbar = ttk.Scrollbar(users_window, orient=VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side=LEFT, fill=BOTH, expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side=RIGHT, fill=Y, padx=(0, 10), pady=10)

        for user in users:
            tree.insert('', END, values=(user[0], user[1], user[2]))

        Button(users_window, text="بستن", command=users_window.destroy,
               bg="red", fg="white", width=15, font=("Arial", 10)).pack(pady=10)

    except sqlite3.Error as e:
        messagebox.showerror("خطا", f"خطا در دریافت اطلاعات: {e}")


def add_book():
    def save_book():
        name = entry_name.get()
        price = entry_price.get()
        if name and price:
            cursor.execute("INSERT INTO book (name, price) VALUES (?, ?)", (name, float(price)))
            conn.commit()
            messagebox.showinfo("موفق", "کتاب با موفقیت اضافه شد!")
            add_book_window.destroy()
        else:
            messagebox.showwarning("خطا", "لطفا همه فیلدها را پر کنید!")

    add_book_window = Toplevel(window, bg='pink')
    add_book_window.title("افزودن کتاب")
    add_book_window.geometry("300x200")

    Label(add_book_window, text="نام کتاب:", bg='pink').pack(pady=5)
    entry_name = Entry(add_book_window)
    entry_name.pack(pady=5)

    Label(add_book_window, text="قیمت:", bg='pink').pack(pady=5)
    entry_price = Entry(add_book_window)
    entry_price.pack(pady=5)

    Button(add_book_window, text="ذخیره", command=save_book).pack(pady=10)

def search_book():
    def find_book():
        book_name = entry_book_name.get()
        cursor.execute("SELECT name, price FROM book WHERE name=?", (book_name,))
        result = cursor.fetchone()
        if result:
            messagebox.showinfo("اطلاعات کتاب", f"نام کتاب: {result[0]}\nقیمت:{result[1]}")
        else:
            messagebox.showwarning("خطا", "کتابی با این نام پیدا نشد!")

    search_book_window = Toplevel(window, bg='pink')
    search_book_window.title("جستجوی کتاب")
    search_book_window.geometry("300x150")

    Label(search_book_window, text="نام کتاب:", bg='pink').pack(pady=5)
    entry_book_name = Entry(search_book_window)
    entry_book_name.pack(pady=5)

    Button(search_book_window, text="جستجو", command=find_book).pack(pady=10)


def delete_book():
    def remove_book():
        book_id = entry_book_id.get()
        if book_id:
            cursor.execute("DELETE FROM book WHERE name=?", (book_id,))
            conn.commit()
            if cursor.rowcount == 0:
                messagebox.showwarning("خطا", "کتابی بااین نام وجود ندارد!")
            else:
                messagebox.showinfo("موفق", "کتاب با موفقیت حذف شد!")
            delete_book_window.destroy()
        else:
            messagebox.showwarning("خطا", "لطفا نام کتاب را وارد کنید!")

    delete_book_window = Toplevel(window, bg='pink')
    delete_book_window.title("حذف کتاب")
    delete_book_window.geometry("300x150")

    Label(delete_book_window, text="نام کتاب:", bg='pink').pack(pady=5)
    entry_book_id = Entry(delete_book_window)
    entry_book_id.pack(pady=5)

    Button(delete_book_window, text="حذف", command=remove_book).pack(pady=10)


def show_books_list():
    """نمایش لیست تمام کتاب‌ها"""
    books_window = Toplevel(window,bg='pink')
    books_window.title("لیست کتاب‌ها")
    books_window.geometry("700x550")
    books_window.config(bg="lightgreen")

    header_frame = Frame(books_window, bg="pink", height=40)
    header_frame.pack(fill=X, pady=(0, 10))

    Label(header_frame, text="لیست تمام کتاب‌های کتابخانه",
          font=("Arial", 16, "bold"), fg="white", bg="pink").pack(pady=5)

    try:
        cursor.execute("""
            SELECT b.bookId, b.name, b.price, 
                   COUNT(br.borrowID) as borrow_count,
                   SUM(CASE WHEN br.status = 'borrowed' THEN 1 ELSE 0 END) as borrowed_count
            FROM book b
            LEFT JOIN borrows br ON b.bookId = br.bookID
            GROUP BY b.bookId
            ORDER BY b.name
        """)
        books = cursor.fetchall()

        if not books:
            Label(books_window, text="هیچ کتابی در سیستم ثبت نشده است!",
                  font=("Arial", 14), fg="red", bg="lightgreen").pack(pady=50)
            return

        columns = ('id', 'name', 'price', 'total_borrow', 'borrowed')
        tree = ttk.Treeview(books_window, columns=columns, show='headings', height=15)

        tree.heading('id', text="شناسه")
        tree.heading('name', text="نام کتاب")
        tree.heading('price', text="قیمت (تومان)")
        tree.heading('total_borrow', text="تعداد امانت")
        tree.heading('borrowed', text="در امانت")

        tree.column('id', width=70, anchor='center')
        tree.column('name', width=200, anchor='center')
        tree.column('price', width=120, anchor='center')
        tree.column('total_borrow', width=100, anchor='center')
        tree.column('borrowed', width=100, anchor='center')

        scrollbar = ttk.Scrollbar(books_window, orient=VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side=LEFT, fill=BOTH, expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side=RIGHT, fill=Y, padx=(0, 10), pady=10)

        for book in books:
            book_id, name, price, total_borrow, borrowed = book
            borrowed = borrowed if borrowed else 0
            total_borrow = total_borrow if total_borrow else 0

            status_text = f"{borrowed} عدد"
            if borrowed > 0:
                status_text += " 🔴"
            else:
                status_text += " 🟢"

            tree.insert('', END, values=(
                book_id,
                name,
                f"{price:,.0f}",
                total_borrow,
                status_text
            ))

        Button(books_window, text="بستن", command=books_window.destroy,
               bg="red", fg="white", width=15, font=("Arial", 10)).pack(pady=10)

    except sqlite3.Error as e:
        messagebox.showerror("خطا", f"خطا در دریافت اطلاعات: {e}")


def edit_book():
    def update_book():
        old_name = entry_book_name.get()
        name = entry_name.get()
        price = entry_price.get()
        if old_name and name and price:
            cursor.execute("UPDATE  book SET name=?, price=? WHERE name=?", (name, float(price), old_name))
            conn.commit()
            messagebox.showinfo("موفق", "کتاب با موفقیت ویرایش شد!")
            edit_book_window.destroy()
        else:
            messagebox.showwarning("خطا", "لطفا همه فیلدها را پر کنید!")

    edit_book_window = Toplevel(window, bg='pink')
    edit_book_window.title("ویرایش کتاب")
    edit_book_window.geometry("300x300")

    Label(edit_book_window, text="نام کتاب :", bg='pink').pack(pady=5)
    entry_book_name = Entry(edit_book_window)
    entry_book_name.pack(pady=5)

    Label(edit_book_window, text="نام جدید:", bg='pink').pack(pady=5)
    entry_name = Entry(edit_book_window)
    entry_name.pack(pady=5)

    Label(edit_book_window, text="قیمت جدید:", bg='pink').pack(pady=5)
    entry_price = Entry(edit_book_window)
    entry_price.pack(pady=5)

    Button(edit_book_window, text="ویرایش", command=update_book).pack(pady=10)


def add_invoice():
    invoice_window = Toplevel(window, bg='pink')
    invoice_window.title("ایجاد فاکتور جدید")
    invoice_window.geometry("630x650")

    cursor.execute("SELECT name, price FROM book")
    menu = cursor.fetchall()
    book_prices = {name: price for name, price in menu}

    Label(invoice_window, text="انتخاب کتاب:",bg='pink').pack(pady=5)
    combo_book = ttk.Combobox(invoice_window, values=list(book_prices.keys()))
    combo_book.pack(pady=5)

    Label(invoice_window, text="قیمت:",bg='pink').pack(pady=5)
    label_price = Label(invoice_window, text="")
    label_price.pack(pady=5)

    def update_price(event):
        book_name = combo_book.get()
        if book_name in book_prices:
            label_price.config(text=f"{book_prices[book_name]}")

    combo_book.bind("<<ComboboxSelected>>", update_price)

    def remove_item():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("خطا", "لطفا یک سطر را انتخاب کنید")
            return
        item = selected[0]
        values = tree.item(item, 'values')
        value_cast = (values[0], int(values[1]), float(values[2]))
        tree.delete(item)
        invoice_items.remove(value_cast)
        total = sum(item[2] for item in invoice_items)
        totallbl.configure(text=total)

    def add_to_list():
        book_name = combo_book.get()
        quantity = int(entry_quantity.get())
        price = book_prices[book_name]
        total_price = quantity * price
        invoice_items.append((book_name, quantity, total_price))
        total = sum(item[2] for item in invoice_items)
        totallbl.configure(text=total)
        tree.insert('', END, values=[book_name, quantity, total_price])

    def get_bookID(book):
        cursor.execute("SELECT bookId FROM book WHERE name=?", (book,))
        menu1 = cursor.fetchone()
        return menu1[0]

    def submit_invoice():
        total = totallbl.cget("text")
        messagebox.showinfo("فاکتور", f"قیمت نهایی:{total}")
        cursor.execute("INSERT INTO invoices (userID,total_price) VALUES (?,?)", (userid, total))
        invoice_id = cursor.lastrowid

        for item in invoice_items:
            bookid = get_bookID(item[0])
            cursor.execute("INSERT INTO invoice_item (invoice_id, bookID, quantity, price) VALUES (?,?,?,?)",
                           (invoice_id, bookid, item[1], item[2]))
            conn.commit()
        invoice_window.destroy()

    Label(invoice_window, text="تعداد:").pack(pady=5)
    entry_quantity = Entry(invoice_window)
    entry_quantity.pack(pady=5)

    Button(invoice_window, text="افزودن به فاکتور", command=add_to_list).pack(pady=10)

    f = Frame(invoice_window, width=450)
    f.pack(fill=BOTH, expand=1)
    f.grid_rowconfigure(0, weight=3)
    f.grid_rowconfigure(1, weight=1)

    columns = ('bookname', 'quantity', 'fee')
    tree = ttk.Treeview(f, columns=columns, show='headings')
    tree.heading('bookname', text="نام کتاب")
    tree.heading('quantity', text="تعداد")
    tree.heading('fee', text="قیمت")
    tree.grid(pady=5, padx=10)

    f10 = Frame(f, width=450)
    f10.grid(row=1, column=0, padx=10)

    rb = Button(f10, text="حذف", width=20, bg='red', command=remove_item)
    rb.grid(row=0, column=0, padx=10, sticky='snwe')
    Button(f10, text="ثبت فاکتور", width=20, bg="green", command=submit_invoice).grid(row=0, column=1, padx=10)

    invoice_items = []
    totallbl = Label(f10, text="-----------", background="light Blue", width=20)
    totallbl.grid(row=0, column=2, sticky='snwe', padx=10)




def borrow_book():
    """امانت دادن کتاب به کاربر"""
    def save_borrow():
        user_phone = entry_user_phone.get()
        book_name = entry_book_name.get()

        if not user_phone or not book_name:
            messagebox.showwarning("خطا", "لطفا همه فیلدها را پر کنید!")
            return

        cursor.execute("SELECT userID, name FROM Users WHERE phone=?", (user_phone,))
        user = cursor.fetchone()
        if not user:
            messagebox.showwarning("خطا", "کاربری با این شماره تلفن یافت نشد!")
            return

        cursor.execute("SELECT bookId, name, price FROM book WHERE name=?", (book_name,))
        book = cursor.fetchone()
        if not book:
            messagebox.showwarning("خطا", "کتابی با این نام یافت نشد!")
            return

        cursor.execute("SELECT COUNT(*) FROM borrows WHERE bookID=? AND status='borrowed'", (book[0],))
        borrowed_count = cursor.fetchone()[0]
        if borrowed_count > 0:
            messagebox.showwarning("خطا", "این کتاب در حال حاضر به امانت رفته است!")
            return

        from datetime import datetime
        borrow_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute('''
            INSERT INTO borrows (userID, bookID, borrow_date, status)
            VALUES (?, ?, ?, ?)
        ''', (user[0], book[0], borrow_date, 'borrowed'))
        conn.commit()

        messagebox.showinfo("موفق", f"کتاب '{book[1]}' به کاربر '{user[1]}' امانت داده شد!")
        borrow_window.destroy()

    borrow_window = Toplevel(window,bg='pink')
    borrow_window.title("امانت کتاب")
    borrow_window.geometry("350x250")
    borrow_window.config(bg="lightblue")

    Label(borrow_window, text="شماره تلفن کاربر:", font=("Arial", 11), bg="pink").pack(pady=10)
    entry_user_phone = Entry(borrow_window, width=25)
    entry_user_phone.pack(pady=5)

    Label(borrow_window, text="نام کتاب:", font=("Arial", 11), bg="pink").pack(pady=10)
    entry_book_name = Entry(borrow_window, width=25)
    entry_book_name.pack(pady=5)

    Button(borrow_window, text="ثبت امانت", command=save_borrow, bg="green", fg="white", width=15).pack(pady=15)
    Button(borrow_window, text="انصراف", command=borrow_window.destroy, bg="red", fg="white", width=15).pack(pady=5)


def return_book():
    """برگشت کتاب از کاربر"""
    def save_return():
        user_phone = entry_user_phone.get()
        book_name = entry_book_name.get()

        if not user_phone or not book_name:
            messagebox.showwarning("خطا", "لطفا همه فیلدها را پر کنید!")
            return

        cursor.execute("SELECT userID, name FROM Users WHERE phone=?", (user_phone,))
        user = cursor.fetchone()
        if not user:
            messagebox.showwarning("خطا", "کاربری با این شماره تلفن یافت نشد!")
            return

        cursor.execute("SELECT bookId, name FROM book WHERE name=?", (book_name,))
        book = cursor.fetchone()
        if not book:
            messagebox.showwarning("خطا", "کتابی با این نام یافت نشد!")
            return

        cursor.execute('''
            SELECT borrowID, borrow_date FROM borrows 
            WHERE userID=? AND bookID=? AND status='borrowed'
        ''', (user[0], book[0]))
        borrow = cursor.fetchone()

        if not borrow:
            messagebox.showwarning("خطا", "این کتاب به این کاربر امانت داده نشده است!")
            return

        from datetime import datetime
        return_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute('''
            UPDATE borrows SET return_date=?, status='returned'
            WHERE borrowID=?
        ''', (return_date, borrow[0]))
        conn.commit()

        messagebox.showinfo("موفق", f"کتاب '{book[1]}' توسط کاربر '{user[1]}' برگشت داده شد!")
        return_window.destroy()

    return_window = Toplevel(window,bg='pink')
    return_window.title("برگشت کتاب")
    return_window.geometry("350x250")
    return_window.config(bg="lightyellow")

    Label(return_window, text="شماره تلفن کاربر:", font=("Arial", 11), bg="pink").pack(pady=10)
    entry_user_phone = Entry(return_window, width=25)
    entry_user_phone.pack(pady=5)

    Label(return_window, text="نام کتاب:", font=("Arial", 11), bg="pink").pack(pady=10)
    entry_book_name = Entry(return_window, width=25)
    entry_book_name.pack(pady=5)

    Button(return_window, text="ثبت برگشت", command=save_return, bg="green", fg="white", width=15).pack(pady=15)
    Button(return_window, text="انصراف", command=return_window.destroy, bg="red", fg="white", width=15).pack(pady=5)


def show_borrowed_books():
    """نمایش لیست کتاب‌های امانت داده شده با جزئیات بیشتر"""
    borrowed_window = Toplevel(window,bg='pink')
    borrowed_window.title("کتاب‌های در امانت")
    borrowed_window.geometry("800x500")
    borrowed_window.config(bg="lightyellow")

    header_frame = Frame(borrowed_window, bg="pink", height=40)
    header_frame.pack(fill=X, pady=(0, 10))

    Label(header_frame, text="کتاب‌های در امانت", font=("Arial", 16, "bold"), fg="white", bg="pink").pack(pady=5)

    try:
        cursor.execute('''
            SELECT 
                b.name as book_name,
                u.name as user_name,
                u.phone,
                br.borrow_date,
                julianday('now') - julianday(br.borrow_date) as days_borrowed
            FROM borrows br
            JOIN book b ON br.bookID = b.bookId
            JOIN Users u ON br.userID = u.userID
            WHERE br.status = 'borrowed'
            ORDER BY br.borrow_date DESC
        ''')
        borrowed_list = cursor.fetchall()

        if not borrowed_list:
            Label(borrowed_window, text="هیچ کتابی در امانت نیست!",
                  font=("Arial", 14), fg="green", bg="pink").pack(pady=50)
            return

        columns = ('book_name', 'user_name', 'phone', 'borrow_date', 'days', 'status')
        tree = ttk.Treeview(borrowed_window, columns=columns, show='headings', height=15)

        tree.heading('book_name', text="نام کتاب")
        tree.heading('user_name', text="نام کاربر")
        tree.heading('phone', text="تلفن کاربر")
        tree.heading('borrow_date', text="تاریخ امانت")
        tree.heading('days', text="روزهای گذشته")
        tree.heading('status', text="وضعیت")

        tree.column('book_name', width=150)
        tree.column('user_name', width=120)
        tree.column('phone', width=120)
        tree.column('borrow_date', width=150)
        tree.column('days', width=80, anchor='center')
        tree.column('status', width=100, anchor='center')

        scrollbar = ttk.Scrollbar(borrowed_window, orient=VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side=LEFT, fill=BOTH, expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side=RIGHT, fill=Y, padx=(0, 10), pady=10)

        for item in borrowed_list:
            days = int(item[4]) if item[4] else 0
            if days > 14:
                status_display = "🔴 دیرکرد"
            elif days > 7:
                status_display = "🟡 در شرف دیرکرد"
            else:
                status_display = "🟢 در موعد"

            tree.insert('', END, values=(
                item[0], item[1], item[2], item[3],
                f"{days} روز", status_display
            ))

        total_label = Label(borrowed_window,
                            text=f"تعداد کل کتاب‌های در امانت: {len(borrowed_list)}",
                            font=("Arial", 12, "bold"), fg="blue", bg="lightyellow")
        total_label.pack(pady=5)

        Button(borrowed_window, text="بستن", command=borrowed_window.destroy,
               bg="red", fg="white", width=15, font=("Arial", 10)).pack(pady=10)

    except sqlite3.Error as e:
        messagebox.showerror("خطا", f"خطا در دریافت اطلاعات: {e}")

def search_borrow_history():
    """جستجوی تاریخچه امانت یک کاربر"""
    def search_history():
        user_phone = entry_phone.get()
        if not user_phone:
            messagebox.showwarning("خطا", "لطفا شماره تلفن را وارد کنید!")
            return

        cursor.execute("SELECT userID FROM Users WHERE phone=?", (user_phone,))
        user = cursor.fetchone()
        if not user:
            messagebox.showwarning("خطا", "کاربری با این شماره تلفن یافت نشد!")
            return

        cursor.execute('''
            SELECT b.name, br.borrow_date, br.return_date, br.status
            FROM borrows br
            JOIN book b ON br.bookID = b.bookId
            WHERE br.userID=?
            ORDER BY br.borrow_date DESC
        ''', (user[0],))
        history = cursor.fetchall()

        history_window = Toplevel(window,bg='pink')
        history_window.title("تاریخچه امانت کاربر")
        history_window.geometry("700x400")

        columns = ('book_name', 'borrow_date', 'return_date', 'status')
        tree = ttk.Treeview(history_window, columns=columns, show='headings', height=15)

        tree.heading('book_name', text="نام کتاب")
        tree.heading('borrow_date', text="تاریخ امانت")
        tree.heading('return_date', text="تاریخ برگشت")
        tree.heading('status', text="وضعیت")

        tree.column('book_name', width=150)
        tree.column('borrow_date', width=200)
        tree.column('return_date', width=200)
        tree.column('status', width=100)

        tree.pack(pady=10, padx=10, fill=BOTH, expand=True)

        for item in history:
            status_text = "در امانت" if item[3] == 'borrowed' else "برگشت داده شده"
            return_text = item[2] if item[2] else "---"
            tree.insert('', END, values=(item[0], item[1], return_text, status_text))

        if not history:
            Label(history_window, text="این کاربر هیچ کتابی امانت نگرفته است!", font=("Arial", 12)).pack(pady=50)

    search_window = Toplevel(window,bg='pink')
    search_window.title("جستجوی تاریخچه امانت")
    search_window.geometry("350x150")

    Label(search_window, text="شماره تلفن کاربر:", font=("Arial", 11),bg='pink').pack(pady=10)
    entry_phone = Entry(search_window, width=25)
    entry_phone.pack(pady=5)

    Button(search_window, text="جستجو", command=search_history, bg="green", fg="white", width=15).pack(pady=10)




bg_image = PhotoImage(file="78.png")
bg_label = Label(window, image=bg_image, width=400, height=600)
bg_label.pack(fill=BOTH, expand=True, side=TOP)


menubar = Menu(window)
window.configure(menu=menubar)


user_menu = Menu(menubar, tearoff=0)
user_menu.add_command(label="ورود اعضا", command=signin)
user_menu.add_command(label="ثبت اعضای جدید", command=create_user)
user_menu.add_command(label="ویرایش اعضا", command=edit_user)
user_menu.add_command(label="حذف اعضا", command=delete_user)
user_menu.add_separator()
user_menu.add_command(label="📋 لیست اعضا", command=show_users_list)
menubar.add_cascade(label="اعضا", menu=user_menu)


book_menu = Menu(menubar, tearoff=0)
book_menu.add_command(label="ثبت کتاب جدید", command=add_book)
book_menu.add_command(label="جستجوی کتاب", command=search_book)
book_menu.add_command(label="ویرایش کتاب", command=edit_book)
book_menu.add_command(label="حذف کتاب", command=delete_book)
book_menu.add_separator()  # خط جداکننده
book_menu.add_command(label="📚 لیست کتاب‌ها", command=show_books_list)
menubar.add_cascade(label="کتاب", menu=book_menu)


invoice_menu = Menu(menubar, tearoff=0)
invoice_menu.add_command(label="افزودن به فاکتور", command=add_invoice)
menubar.add_cascade(label="خرید کتاب", menu=invoice_menu)


borrow_menu = Menu(menubar, tearoff=0)
borrow_menu.add_command(label="امانت کتاب", command=borrow_book)
borrow_menu.add_command(label="برگشت کتاب", command=return_book)
borrow_menu.add_command(label="لیست کتاب‌های امانت", command=show_borrowed_books)
borrow_menu.add_command(label="تاریخچه امانت کاربر", command=search_borrow_history)
menubar.add_cascade(label="امانت", menu=borrow_menu)

window.mainloop()