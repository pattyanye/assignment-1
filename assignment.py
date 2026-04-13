class User():
    def __init__(self, user, password, role="customer"):
        self.user = user
        self.password = password
        self.role = role

    def simpan(self):
         with open("user.txt", "a") as file:
          file.write(f"{self.user},{self.password},{self.role}\n")

    def cek_login(self, user, password):
        try:
            with open("user.txt", "r") as file:
                for line in file:
                    data = line.strip().split(",")
                    if len(data) >= 2:
                        saved_user = data[0]
                        saved_pass = data[1]
                        saved_role = data[2] if len(data) > 2 else "customer"
                        if saved_user == user and saved_pass == password:
                            return saved_role 
            return None
        except FileNotFoundError:
            return None

class Produk():
    def __init__(self, kode_barang, nama_barang, harga_modal, harga_jual, stok):
        self.kode_barang = kode_barang
        self.nama_barang = nama_barang
        self.harga_modal = harga_modal
        self.harga_jual = harga_jual
        self.stok = stok
    def simpan(self):
        with open("produk.txt", "a") as file:
            file.write(f"{self.kode_barang},{self.nama_barang},{self.harga_modal},{self.harga_jual},{self.stok}\n")

class Order():
    def __init__(self, order_id, customer_name, product_code, product_name, quantity, total_harga, total_modal):
        self.order_id = order_id
        self.customer_name = customer_name
        self.product_code = product_code
        self.product_name = product_name
        self.quantity = quantity
        self.total_harga = total_harga
        self.total_modal = total_modal
    def simpan(self):
        with open("transaksi.txt", "a") as file:
            file.write(f"{self.order_id},{self.customer_name},{self.product_code},{self.product_name},{self.quantity},{self.total_harga},{self.total_modal}\n")

#Products
def load_products():
    products = []
    try:
        with open("produk.txt", "r") as file:  # ✅ Baca dari produk.txt
            for line in file:
                data = line.strip().split(",")
                if len(data) >= 5:
                    products.append(Produk(data[0], data[1], int(data[2]), int(data[3]), int(data[4])))
    except FileNotFoundError:
        pass
    return products                

def save_all_products(products):
    """Save all products to file"""
    with open("produk.txt", "w") as file:
        for p in products:
            file.write(f"{p.kode_barang},{p.nama_barang},{p.harga_modal},{p.harga_jual},{p.stok}\n")

def generate_product_code():
    products = load_products()
    if not products:
        return "001"
    else:
        code = products[-1].kode_barang
        import re
        numbers = re.findall(r'\d+', code)
        if numbers:
            num = int(numbers[-1]) + 1
        else:
            num = 1
        
        if num < 10:
            return f"00{num}"
        elif num < 100:
            return f"0{num}"
        else:
            return f"{num}"

#Admin
def admin_tambah_produk(products=None):
    kode_barang = generate_product_code()
    nama_barang = input("Nama Barang:")
    harga_modal = int(input("Harga Modal:Rp"))
    harga_jual = int(input("Harga Jual:"))
    stok = int(input("Stok Awal:"))
    product = Produk(kode_barang, nama_barang, harga_modal, harga_jual, stok)
    product.simpan()
    print(f"\nProduk {nama_barang} (Kode: {kode_barang}) berhasil ditambahkan")
    print(f"Keuntungan per barang: Rp{harga_jual - harga_modal}")

def admin_lihat_produk(products):
    if not products:
        print("Produk Kosong")
        return
    print("Daftar Produk")
    print(f"{'Kode':<8} {'Nama Produk':<25} {'Harga Modal':<15} {'Harga Jual':<15} {'Stok':<8}")
    for p in products:
        print(f"{p.kode_barang:<8} {p.nama_barang:<25} Rp{p.harga_modal:>12,} Rp{p.harga_jual:>12,} {p.stok:>8}")

def admin_update_stok(products):
    if not products:
        print("Produk Kosong")
        return
    admin_lihat_produk(products)
    kode = input("Masukkan kode produk yang akan di update:")
    for p in products:
        if p.kode_barang == kode:
            print(f"\nProduk: {p.nama_barang}")
            print(f"Stok saat ini: {p.stok}")
            new_stok = int(input("Stok baru: "))
            p.stok = new_stok
            save_all_products(products)
            print(f"Stok produk {p.nama_barang} berhasil diupdate menjadi {new_stok}")
            return

def admin_hapus_produk(products):
    if not products:
        print("Produk Kosong")
        return
    admin_lihat_produk(products)
    kode = input("Masukkan kode produk yang akan dihapus")
    found = False
    for i in range(len(products)):
        if products[i].kode_barang == kode:
            found = True
            confirm = input(f"Yakin ingin menghapus {products[i].nama_barang}? (y/n): ")
            if confirm == 'y' or confirm == 'Y':
                del products[i]
                save_all_products(products)
                print(f"Produk berhasil dihapus")
            break
    
    if not found:
        print("Kode produk tidak ditemukan")

#Orders
def lihat_orders():
    orders = []
    try:
        with open("transaksi.txt", "r") as file: 
            for line in file:
                data = line.strip().split(",")
                if len(data) >= 7:
                    orders.append(Order(data[0], data[1], data[2], data[3], 
                                       int(data[4]), int(data[5]), int(data[6])))
    except FileNotFoundError:
        pass
    return orders

def admin_lihat_order(orders):
    if not orders:
        print("Belum ada order")
        return
    print("Semua Orderan:")
    print(f"{'Order ID':<12} {'Customer':<15} {'Produk':<20} {'Qty':<5} {'Total Harga':<15} {'Total Modal':<15}")
    for o in orders:
        print(f"{o.order_id:<12} {o.customer_name:<15} {o.product_name:<20} {o.quantity:<5} Rp{o.total_harga:>12,} Rp{o.total_modal:>12,}")

def admin_total_penjualan(orders):
    if not orders:
        print("Tidak ada order")
        return
    total_revenue = 0
    total_modal = 0
    for o in orders:
        total_revenue = total_revenue + o.total_harga
        total_modal = total_modal + o.total_modal
    total_profit = total_revenue - total_modal
    print("Penjualan:")
    print(f"Total Revenue: Rp{total_revenue:,}")
    print(f"Total Modal: Rp{total_modal:,}")
    print(f"Total Profit: Rp{total_profit:,}")

def customer_lihat_riwayat(orders, username):
    customer_orders = []
    for o in orders:
        if o.customer_name == username:
            customer_orders.append(o)
    if not customer_orders:
        print("Tidak ada pembelian")
        return
    print(f"{'Order ID':<12} {'Produk':<20} {'Jumlah':<8} {'Total Harga':<15}")
    for o in customer_orders:
        print(f"{o.order_id:<12} {o.product_name:<20} {o.quantity:<8} Rp{o.total_harga:>12,}")

#Customer
def customer_lihat_produk(products):
    if not products:
        print("Produk Kosong")
        return
    print(f"{'Kode':<8} {'Nama Produk':<25} {'Harga Jual':<15} {'Stok':<8}")
    for p in products:
        if p.stok > 0:
            print(f"{p.kode_barang:<8} {p.nama_barang:<25} Rp{p.harga_jual:>12,} {p.stok:>8}")

def generate_order_id():
    orders = lihat_orders()
    if not orders:
        return "001"
    else:
        last_id = orders[-1].order_id
        num = int(last_id) + 1
        if num < 10:
            return f"00{num}"
        elif num < 100:
            return f"0{num}"
        else:
            return f"{num}"

def customer_beli_produk(products, username):
    if not products:
        print("Tidak ada produk")
        return
    customer_lihat_produk(products)
    kode = input("Masukkan kode produk yang ingin dibeli: ")
    found = False
    for p in products:
        if p.kode_barang == kode:
            found = True
            
            if p.stok <= 0:
                print("Stok produk kosong!")
                return
            
            print(f"\nProduk: {p.nama_barang}")
            print(f"Harga Jual: Rp{p.harga_jual:,}")
            print(f"Stok tersedia: {p.stok}")
            qty = int(input("Jumlah yang ingin dibeli: "))
            
            if qty > p.stok:
                print(f"Maaf, stok tidak mencukupi! Stok tersedia: {p.stok}")
                return
            
            total_harga = p.harga_jual * qty
            total_modal = p.harga_modal * qty
            
            print(f"\nTotal Harga: Rp{total_harga:,}")
            
            confirm = input("Konfirmasi pembelian? (y/n): ")
            if confirm.lower() == 'y':
                p.stok = p.stok - qty
                save_all_products(products)
                
                new_order_id = generate_order_id()
                order = Order(new_order_id, username, p.kode_barang, p.nama_barang, 
                             qty, total_harga, total_modal)
                order.simpan()
                
                print(f"\nPembelian berhasil!")
                print(f"Order ID: {new_order_id}")
                print(f"Total Harga: Rp{total_harga:,}")
            break
    
    if not found:
        print("Kode produk tidak ditemukan!")

def register():
    print("Register Akun")
    username = input("Masukkan username:")
    password = input("Masukkan password:")
    try:
        with open("user.txt", "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    data = line.split(",")
                    if len(data) >= 1 and data[0] == username:
                        print("Username sudah ada, Gunakan username lain")
                        return
    except FileNotFoundError:
        pass
    user = User(username, password)
    user.simpan()
    print("Registrasi Berhasil")

def login():
    username = input("Username:")
    password = input("Password:")
    user = User(username, password)
    role = user.cek_login(username, password)
    
    if role:
        print(f"\nSelamat datang, {username}")
        return username, role  # ✅ Kembalikan username dan role
    else:
        print("Username atau password salah")
        return None, None

def admin_menu(username):
    while True:
        print("1. Tambah Produk")
        print("2. Lihat Daftar Produk")
        print("3. Update Stok Produk")
        print("4. Hapus Produk")
        print("5. Lihat Semua Order")
        print("6. Lihat Total Penjualan dan Profit")
        print("7. Logout")

        choice = input("Masukkan angka:")
        products = load_products()
        if choice == "1":
            admin_tambah_produk()
        elif choice == "2":
            admin_lihat_produk(products)
        elif choice =="3":
            admin_update_stok(products)
        elif choice == "4":
            admin_hapus_produk(products)
        elif choice == "5":
            orders = lihat_orders()
            admin_lihat_order(orders)
        elif choice == "6":
            orders = lihat_orders()
            admin_total_penjualan(orders)
        elif choice == "7":
            break
        else:
            print("Pilih angka 1-7")

def customer_menu(username):
    while True:
        print("1. Lihat Daftar Produk")
        print("2. Beli Produk")
        print("3. My Orders")
        print("4. Logout")

        choice = input("Masukkan angka:")
        products = load_products()
        if choice == "1":
            customer_lihat_produk(products)
        elif choice == "2":
            customer_beli_produk(products, username)
        elif choice == "3":
            orders = lihat_orders()
            customer_lihat_riwayat(orders, username)
        elif choice == "4":
            break

def menu_user():
    print("=== ONLINE SHOP SYSTEM ===")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

def admin_user():
    with open("user.txt", "r") as file:
            users = file.readlines()
            for line in users:
                if "admin" in line:
                    return

def create_default_admin():
    """Create default admin if not exists"""
    try:
        with open("user.txt", "r") as file:
            users = file.readlines()
            for line in users:
                if "admin" in line:
                    return
    except FileNotFoundError:
        pass
    
    admin = User("admin", "admin123", "admin")
    admin.simpan()
    print("\nDefault admin created!")
    print("Username: admin")
    print("Password: admin123")

create_default_admin()
while True:
    menu_user()
    choice = input("Pilih menu (1-3): ")
    
    if choice == "1":
        register()
    elif choice == "2":
        username, role = login()
        if username:
            if role == "admin":
                admin_menu(username)
            else:
                customer_menu(username)
    elif choice == "3":
        print("\nTerima kasih telah menggunakan sistem ini")
        break
    else:
        print("Pilihan tidak valid")


