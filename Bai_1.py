from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return students


# Client gửi yêu cầu: GET /géStudents
# FastAPI nhận request và tìm route tương ứng: @app.get("/getStudents")
# Hàm get_students() được thực thi
# Hàm trả về: "Danh sach sinh vien: " + str(students). Trong đó list(students) chuyển thành list Python: ["An", "Binh", "Cuong"] thành chuỗi "['An', 'Binh', 'Cuong']"
# Kết quả cuối cùng: "Danh sach sinh vien: ['An', 'Binh', 'Cuong']"
# FastAPI đóng gói chuỗi này thành JSON và gửi về client: Response:"Danh sach sinh vien: ['An', 'Binh', 'Cuong']" (Đây là JSON String, không phải JSON Array)

# FastAPI được thiết kế để xây dựng REST API, trong đó dữ liệu trao đổi giữa Backend và Frontend thường sử dụng định dạng JSON.

# Đoạn mã hiện tại: @app.get("/getStudents") chưa tuân theo quy ước RESTful vì: Đưa động từ vào URL, Tên endpoint không đúng quy ước, Không khớp với yêu cầu của Frontenduvi