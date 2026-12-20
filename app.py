import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# 1. Tạo dữ liệu sinh viên
data = {
    "Ho_ten": [
        "Nguyen Van An", "Tran Thi Binh",
        "Le Minh Chi", "Pham Quoc Dung",
        "Hoang Thi Ha", "Vo Thanh Lan",
        "Nguyen Duc Minh", "Tran Hoang Nam",
        "Le Thi Phuc", "Pham Minh Trang"
    ],
    "Chuyen_can": [9, 8, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giua_ky": [8, 7, 6, 9, 8, 7, 9, 8, 7, 9],
    "Cuoi_ky": [9, 8, 7, 9, 8, 6, 10, 8, 7, 9]
}

df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(1)

# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. Tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 5. Bảng điểm
st.header("1. Bảng điểm 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# 6. Thống kê
st.header("2. Thống kê kết quả học tập")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", round(df["Tong_ket"].mean(), 2))
col2.metric("Điểm cao nhất", df["Tong_ket"].max())
col3.metric("Điểm thấp nhất", df["Tong_ket"].min())
col4.metric("Số sinh viên đạt", int((df["Tong_ket"] >= 5).sum()))

st.write("Sinh viên có điểm tổng kết cao nhất:")
st.dataframe(df[df["Tong_ket"] == df["Tong_ket"].max()])

st.write("Sinh viên có điểm tổng kết thấp nhất:")
st.dataframe(df[df["Tong_ket"] == df["Tong_ket"].min()])

# 7. Chọn sinh viên
st.header("3. Tra cứu điểm sinh viên")

ten_sv = st.selectbox("Chọn sinh viên:", df["Ho_ten"])

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("Họ tên:", sv["Ho_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

# 8. Biểu đồ
st.header("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)

plt.tight_layout()
st.pyplot(fig)

# 9. Thông tin người tạo
st.markdown("---")
st.caption("Người tạo ứng dụng: Nguyễn Thị Tường Vy")
st.caption("MSSV: Điền MSSV của bạn")
