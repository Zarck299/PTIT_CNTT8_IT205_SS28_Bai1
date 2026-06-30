from abc import ABC, abstractmethod
class Product:
    def __init__(self, product_id, name, price, quantity_sold, discount):
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""
    def calculate_revenue(self, total_revenue, price, quantity_sold, discount):
        return total_revenue == (price * quantity_sold) - discount
    def classify_revenue(self, revenue_type, total_revenue):
        if total_revenue < 5000000:
            return revenue_type == "Thấp"
        elif total_revenue >= 5000000 and total_revenue < 20000000:
            return revenue_type == "Trung bình"
        elif total_revenue >= 20000000 and total_revenue < 50000000:
            return revenue_type == "Khá"
        else:
            revenue_type == "Cao"
    
class Product_Manager:
    def __init__(self):
        self.products = []
        super().__init__(product_id, name, price, quantity_sold, discount, total_revenue, revenue_type)
    def add_product(product_list):
        add_id = input("Nhập mã sản phẩm muốn thêm: ").strip().split()
        if len(add_id) == 0:
            print("Mã sản phẩm không được rỗng")
            return
        for p in product_list:
            if p.product_id == product_id:
                print("Mã sản phẩm đã tồn tại!")
                return
        add_name = input("Nhập giá cho sản phẩm mới: ")
        if len(add_name) == 0:
            print("Tên sản phẩm không được rỗng!")
            return
        add_price = float(input("Nhập giá bán cho sản phẩm: "))
        if add_price < 0:
            print("Gía bán phải lớn hơn hoặc bằng 0")
            return
        quantity_sold = int(input("Số lượng sản phẩm đã bán được: "))
        if quantity_sold < 0 or quantity_sold > 10000:
            print("Số lượng bán phải nằm trong khoảng 0-10000")
            return
        add_discount = float(input("Nhập giảm giá cho sản phẩm: "))
        if add_discount < 0:
            print("Giarm giá của sản phẩm phải lớn hơn hoặc bằng 0!")
            return
        product.append(Product(product_id, name, price, quantity_sold, discount))
        print("Đã thêm sản phẩm thành công!")
        total_revenue = add_price * quantity_sold - add_discount
        if total_revenue < 5000000:
            return revenue_type == "Thấp"
        elif total_revenue >= 5000000 and total_revenue < 20000000:
            return revenue_type == "Trung bình"
        elif total_revenue >= 20000000 and total_revenue < 50000000:
            return revenue_type == "Khá"
        else:
            revenue_type == "Cao"
    def show_all(product_list):
        if not product_list:
            print("Danh sách sản phẩm đang rỗng!")
            return
        print("ID: ", type(product_list).__id__)
        print("Tên sản phẩm: ", product_list.__name__)
        print("Gía cả: ", product_list.__price__)
        print("Số lượng đã bán: ", product_list.__quantity_sold__)
        print("Giảm giá: ", product_list.__discount__)
        print("Tổng doanh thu: ", product_list.__total_revenue__)
        print("Phân loại: ", product_list.__revenue_type__)
    def update_product(product_list):
        update_id = input("Nhập id sản phẩm cần cập nhật: ")
        found = None
        for product in products:
            if product.update_id == product_id:
                found = product
                break
        if found is None:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return
        else:
            update_price = float(input("Nhập giá mới cho sản phẩm: "))
            if update_price < 0:
                print("Gía bán phải lớn hơn hoặc bằng 0")
                return
            update_quantity_sold = int(input("Nhập số lượng đã bán mới: "))
            if update_quantity_sold < 0 or update_quantity_sold > 10000:
                print("Số lượng bán phải nằm trong khoảng 0-10000")
                return
            update_discount = float(input("Nhập giảm giá mới: "))
            if update_discount < 0:
                print("Giarm giá của sản phẩm phải lớn hơn hoặc bằng 0!")
                return
            update_total_revenue = update_price * update_quantity_sold - update_discount
            if update_total_revenue < 5000000:
                return revenue_type == "Thấp"
            elif update_total_revenue >= 5000000 and update_total_revenue < 20000000:
                return revenue_type == "Trung bình"
            elif update_total_revenue >= 20000000 and update_total_revenue < 50000000:
                return update_revenue_type == "Khá"
            else:
                update_revenue_type == "Cao"
    def delete_product(product_list):
        delete_id = input("Nhập mã sản phẩm cần xóa: ")
        for product in products:
            if product.delete_id == product_id:
                found = product
                break
        if found is None:
            print("Không tìm thấy sản phẩm cần xóa!")
            return
        else:
            delete_choice = input("Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ").upper()
            if delete_choice == "Y" or "y":
                product.delete(delete_id)
                print("Đã xóa sản phẩm thành công!")
            elif delete_choice == "N":
                print("Đã hủy thao tác xóa")
                return
    def search_product():
        pass
    def statistics():
        pass
def print_menu():
    while True:
        print("================ MENU ================")
        print("1. Hiển thị danh sách sản phẩm")
        print("2. Thêm sản phẩm mới")
        print("3. Cập nhật sản phẩm")
        print("4. Xóa sản phẩm")
        print("5. Tìm kiếm sản phẩm")
        print("6. Thoát")
        choice = int(input("Nhập lựa chọn của bạn: "))
        if choice == 1:
            show_all(product)
        elif choice == 2:
            add_product(product_list)
        elif choice == 3:
            update_product(product_list)
        elif choice == 4:
            delete_product(product_list)
        elif choice == 5:
            print("Tìm kiếm sản phẩm...")
            return
        elif choice == 6:
            print("Đang thoát chương trình...")
            break
        else:
            print("Lựa chọn không hợp lệ!")
            return