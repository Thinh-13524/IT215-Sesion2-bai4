# 1: Phân tích Input/Output
# Input: Danh sách books
# Output: JSON gồm message và data chứa các sách sắp hết hàng
# Điều kiện sách sắp hết hàng: quantity <= 5
# 2: Đề xuất giải pháp
# Giải pháp 1: Dùng vòng lặp for
# Duyệt từng sách
# Kiểm tra có trường quantity
# Bỏ qua nếu quantity < 0
# Thêm vào danh sách kết quả nếu quantity <= 5
# Giải pháp 2: Dùng List Comprehension
# Lọc trực tiếp bằng một biểu thức ngắn gọn
# Kết hợp các điều kiện kiểm tra dữ liệu
# 3: So sánh và lựa chọn
# Tiêu chí	                Vòng lặp for	        List Comprehension
# Độ dễ hiểu	            Cao	T                   rung bình
# Độ ngắn gọn	            Thấp	                Cao
# Dễ xử lý bẫy dữ liệu	    Cao	                    Trung bình
# Dễ bảo trì	            Cao	                    Trung bình
# Lựa chọn: Vòng lặp for vì dễ đọc, dễ xử lý các trường hợp thiếu quantity hoặc quantity < 0
# 4: Các bước xử lý
# Khởi tạo FastAPI
# Khai báo danh sách books
# Tạo endpoint GET /books/low-stock
# Duyệt danh sách sách
# Bỏ qua sách thiếu quantity
# Bỏ qua sách có quantity < 0
# Lấy các sách có quantity <= 5
# Nếu không có kết quả, trả về:
# {
#     "message": "Không có sách nào sắp hết hàng",
#     "data": []
# }
# Nếu có kết quả, trả về danh sách sách sắp hết hàng

from fastapi import FastAPI

app = FastAPI()
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]
@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []
    for book in books:
        if "quantity" not in book:
            continue
        if book["quantity"] < 0:
            continue
        if book["quantity"] <= 5:
            low_stock_books.append(book)
    if not low_stock_books:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }