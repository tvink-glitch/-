import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("light")  
ctk.set_default_color_theme("blue")

class FullECommerceApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Е-Коммерція: Магазин Одягу (Повна версія)")
        self.geometry("900x650")
        self.resizable(False, False)

        # База даних товарів (динамічна)
        self.products = [
            {"name": "Худі Оверсайз Fleece", "category": "Верхній одяг", "price": 1200},
            {"name": "Джинси Класичні Blue", "category": "Штани", "price": 1500},
            {"name": "Футболка Базова White", "category": "Футболки", "price": 450}
        ]
        self.cart = []
        self.user_name = ""

        self.main_container = ctk.CTkFrame(self)
        self.main_container.pack(fill="both", expand=True, padx=20, pady=20)

        self.show_auth_screen()

    def clear_container(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()

    # --- ЕКРАН 1: ВИБІР РОЛІ (АВТОРИЗАЦІЯ) ---
    def show_auth_screen(self):
        self.clear_container()
        title = ctk.CTkLabel(self.main_container, text="Система електронної комерції одягу", font=("Arial", 24, "bold"))
        title.pack(pady=40)

        box = ctk.CTkFrame(self.main_container, width=400, height=300)
        box.pack(pady=10, padx=20)

        ctk.CTkLabel(box, text="Оберіть роль для входу в систему:", font=("Arial", 14, "bold")).pack(pady=20)
        
        btn_customer = ctk.CTkButton(box, text="Ввійти як Покупець", width=250, height=40, fg_color="#2e7d32", command=self.go_to_customer_login)
        btn_customer.pack(pady=15)

        btn_operator = ctk.CTkButton(box, text="Ввійти як Оператор (Менеджер)", width=250, height=40, fg_color="#1565c0", command=self.show_operator_screen)
        btn_operator.pack(pady=15)

    def go_to_customer_login(self):
        self.clear_container()
        title = ctk.CTkLabel(self.main_container, text="Вхід для покупця", font=("Arial", 22, "bold"))
        title.pack(pady=40)
        
        self.name_entry = ctk.CTkEntry(self.main_container, width=300, placeholder_text="Введіть ваше ім'я...")
        self.name_entry.pack(pady=10)

        btn_enter = ctk.CTkButton(self.main_container, text="Увійти до магазину", fg_color="#2e7d32", command=self.login_customer)
        btn_enter.pack(pady=15)
        
        btn_back = ctk.CTkButton(self.main_container, text="Назад", fg_color="gray", command=self.show_auth_screen)
        btn_back.pack(pady=5)

    def login_customer(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showerror("Помилка", "Будь ласка, введіть своє ім'я!")
            return
        self.user_name = name
        self.show_catalog_screen()

    # --- ЕКРАН 2: КАТАЛОГ (ДЛЯ ПОКУПЦЯ) ---
    def show_catalog_screen(self):
        self.clear_container()
        header = ctk.CTkFrame(self.main_container, fg_color="transparent")
        header.pack(fill="x", pady=10)

        ctk.CTkLabel(header, text=f"Покупець: {self.user_name}", font=("Arial", 16, "italic")).pack(side="left", padx=10)
        ctk.CTkButton(header, text=f"🛒 Кошик ({len(self.cart)})", fg_color="#2b2b2b", command=self.show_cart_screen).pack(side="right", padx=10)

        items_frame = ctk.CTkScrollableFrame(self.main_container, width=800, height=380)
        items_frame.pack(pady=10, fill="both", expand=True)

        for prod in self.products:
            item = ctk.CTkFrame(items_frame)
            item.pack(fill="x", pady=6, padx=5)
            ctk.CTkLabel(item, text=f"{prod['name']} ({prod['category']})", font=("Arial", 16, "bold")).pack(side="left", padx=15, pady=15)
            ctk.CTkLabel(item, text=f"{prod['price']} грн", font=("Arial", 16, "bold"), text_color="#2e7d32").pack(side="right", padx=20)
            ctk.CTkButton(item, text="Додати в кошик", width=120, command=lambda p=prod: self.add_to_cart(p)).pack(side="right", padx=10)

    def add_to_cart(self, product):
        self.cart.append(product)
        messagebox.showinfo("Успіх", f"Товар успішно додано до кошика!")
        self.show_catalog_screen()

    # --- ЕКРАН 3: КОШИК (ДЛЯ ПОКУПЦЯ) ---
    def show_cart_screen(self):
        self.clear_container()
        ctk.CTkLabel(self.main_container, text="🛍️ Ваш Кошик", font=("Arial", 24, "bold")).pack(pady=15)

        if not self.cart:
            ctk.CTkLabel(self.main_container, text="Ваш кошик порожній.", font=("Arial", 14)).pack(pady=60)
        else:
            total_sum = sum(item['price'] for item in self.cart)
            cart_frame = ctk.CTkScrollableFrame(self.main_container, width=800, height=300)
            cart_frame.pack(pady=10, fill="both", expand=True)

            for idx, item in enumerate(self.cart):
                row = ctk.CTkFrame(cart_frame)
                row.pack(fill="x", pady=4, padx=5)
                ctk.CTkLabel(row, text=f"{idx+1}. {item['name']}", font=("Arial", 14)).pack(side="left", padx=15, pady=8)
                ctk.CTkLabel(row, text=f"{item['price']} грн", font=("Arial", 14, "bold")).pack(side="right", padx=20)

            ctk.CTkLabel(self.main_container, text=f"Загальна вартість: {total_sum} грн", font=("Arial", 18, "bold"), text_color="#2e7d32").pack(pady=15)
            ctk.CTkButton(self.main_container, text="Оформити замовлення", fg_color="#2e7d32", width=250, command=self.show_checkout_screen).pack(pady=5)

        ctk.CTkButton(self.main_container, text="⬅ Назад до каталогу", fg_color="gray", command=self.show_catalog_screen).pack(pady=10)

    # --- ЕКРАН 4: ОПЛАТА (ДЛЯ ПОКУПЦЯ) ---
    def show_checkout_screen(self):
        self.clear_container()
        ctk.CTkLabel(self.main_container, text="💳 Оформлення доставки та оплати", font=("Arial", 22, "bold")).pack(pady=15)

        form = ctk.CTkFrame(self.main_container)
        form.pack(fill="both", expand=True, padx=40, pady=10)

        ctk.CTkLabel(form, text="ПІБ покупця:").pack(anchor="w", padx=20, pady=(10,2))
        self.entry_fio = ctk.CTkEntry(form, width=400)
        self.entry_fio.pack(anchor="w", padx=20)

        ctk.CTkLabel(form, text="Адреса (Нова Пошта):").pack(anchor="w", padx=20, pady=(10,2))
        self.entry_address = ctk.CTkEntry(form, width=400)
        self.entry_address.pack(anchor="w", padx=20)

        ctk.CTkLabel(form, text="Номер карти (16 цифр):").pack(anchor="w", padx=20, pady=(10,2))
        self.entry_card = ctk.CTkEntry(form, width=250)
        self.entry_card.pack(anchor="w", padx=20)

        btn_pay = ctk.CTkButton(form, text="Сплатити замовлення", fg_color="#2e7d32", command=self.process_payment)
        btn_pay.pack(pady=20, padx=20, anchor="w")

        ctk.CTkButton(form, text="Вихід в меню", fg_color="gray", command=self.show_auth_screen).pack(pady=5, padx=20, anchor="w")

    def process_payment(self):
        fio = self.entry_fio.get().strip()
        address = self.entry_address.get().strip()
        card = self.entry_card.get().strip()

        if not fio or not address or not card:
            messagebox.showerror("Помилка", "Заповніть всі поля!")
            return
        if not card.isdigit() or len(card) != 16:
            messagebox.showerror("Помилка", "Картка повинна містити 16 цифр!")
            return

        messagebox.showinfo("Успіх", f"Дякуємо, {fio}! Замовлення оплачено та оформлено на {address}.")
        self.cart.clear()
        self.show_auth_screen()

    # --- ЕКРАН 5: ІНТЕРФЕЙС ОПЕРАТОРА (МЕНЕДЖЕРА) ---
    def show_operator_screen(self):
        self.clear_container()
        ctk.CTkLabel(self.main_container, text="Панель оператора (Управління асортиментом)", font=("Arial", 22, "bold")).pack(pady=15)

        form = ctk.CTkFrame(self.main_container)
        form.pack(fill="x", padx=40, pady=10)

        ctk.CTkLabel(form, text="Назва нового одягу:").pack(anchor="w", padx=20, pady=(10,2))
        self.op_name = ctk.CTkEntry(form, width=400, placeholder_text="Наприклад: Куртка зимова")
        self.op_name.pack(anchor="w", padx=20)

        ctk.CTkLabel(form, text="Категорія:").pack(anchor="w", padx=20, pady=(10,2))
        self.op_cat = ctk.CTkEntry(form, width=400, placeholder_text="Наприклад: Верхній одяг")
        self.op_cat.pack(anchor="w", padx=20)

        ctk.CTkLabel(form, text="Ціна (грн):").pack(anchor="w", padx=20, pady=(10,2))
        self.op_price = ctk.CTkEntry(form, width=200, placeholder_text="2500")
        self.op_price.pack(anchor="w", padx=20)

        btn_add_prod = ctk.CTkButton(form, text="Додати товар в базу магазину", fg_color="#1565c0", command=self.operator_add_product)
        btn_add_prod.pack(pady=20, padx=20, anchor="w")

        ctk.CTkButton(self.main_container, text="Вийти в головне меню ролей", fg_color="gray", command=self.show_auth_screen).pack(pady=10)

    def operator_add_product(self):
        name = self.op_name.get().strip()
        cat = self.op_cat.get().strip()
        price = self.op_price.get().strip()

        if not name or not cat or not price:
            messagebox.showerror("Помилка оператора", "Будь ласка, заповніть усі характеристики товару!")
            return
        try:
            price_int = int(price)
            # Додаємо новий товар в базу програми
            self.products.append({"name": name, "category": cat, "price": price_int})
            messagebox.showinfo("Успішно додано", f"Оператор успішно додав '{name}' до каталогу сайту!")
            
            # Очищуємо поля форми
            self.op_name.delete(0, 'end')
            self.op_cat.delete(0, 'end')
            self.op_price.delete(0, 'end')
        except ValueError:
            messagebox.showerror("Помилка валідації", "Ціна одягу повинна бути цілим числом!")

if __name__ == "__main__":
    app = FullECommerceApp()
    app.mainloop()