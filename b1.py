"""
Khi gọi GET /getStudents, FastAPI thực thi hàm get_students() và trả về chuỗi "Danh sach sinh vien: ['An', 'Binh', 'Cuong']".
API trả về string thay vì JSON array, nên frontend không thể xử lý dữ liệu như một danh sách.
Endpoint /getStudents chưa đúng chuẩn RESTful vì chứa động từ get; nên dùng /students.
Không nên dùng string concat để trả dữ liệu, mà trả về trực tiếp students để FastAPI tự động chuyển thành JSON.
"""

from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return students