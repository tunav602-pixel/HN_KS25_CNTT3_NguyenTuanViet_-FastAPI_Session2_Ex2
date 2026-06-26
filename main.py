from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/student") # Enpoint hiện tại
# Lỗi 404 Nout Found xảy ra trong mã nguồn vì đường dẫn là /student nhưng khi request lại là /students => không tìm thấy => lỗi
# 3. Theo tiêu chuẩn thiết kế RESTful API thì khi endpoint trả về 1 danh sách gồm nhiều mục trên URL 
# Việc dùng student khiến frontend hiểu nhầm tương tác vs 1 sinh viên cụ thể => tên endpoint phải là \students
def get_student():
    return students
# 4. Kết quả trả về bị sai: Dòng students[0] chỉ trả về phần tử đầu tiên trong mảng (tức là sinh viên An có id: 1).
# Sai nghiệp vụ: Khách hàng yêu cầu lấy "danh sách sinh viên", tức là họ muốn nhận về toàn bộ mảng gồm cả 3 sinh viên (An, Binh, Cuong).

#5. Đường dẫn chuẩn RESTful API và đúng nghiệp vụ để lấy danh sách sinh viên nên là:

# GET /students