import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# 1. Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Tạo dữ liệu và tính toán
data = {
    "Họ tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [9.0, 8.0, 7.5, 6.0, 9.5, 8.5, 5.0, 7.0, 4.0, 8.0],
    "Giữa kỳ":    [8.5, 7.0, 8.0, 5.5, 9.0, 7.5, 4.5, 6.5, 4.0, 8.5],
    "Cuối kỳ":    [9.0, 7.5, 8.5, 6.0, 9.5, 8.0, 4.0, 7.0, 3.5, 9.0]
}
df = pd.DataFrame(data)

# Tính điểm tổng kết
df["Tổng kết"] = (0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]).round(2)

# Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 3. Hiển thị bảng điểm
st.subheader("1. Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# 4. Hiển thị thông tin thống kê
st.subheader("2. Thống kê lớp học")
diem_tb = df["Tổng kết"].mean()
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = (df["Tổng kết"] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
    st.metric("Sinh viên điểm cao nhất", f"{sv_max['Họ tên']} ({sv_max['Tổng kết']})")
with col2:
    st.metric("Số sinh viên đạt (>= 5.0)", f"{so_sv_dat} / {len(df)}")
    st.metric("Sinh viên điểm thấp nhất", f"{sv_min['Họ tên']} ({sv_min['Tổng kết']})")

# 5. Danh sách xổ xuống (Selectbox) tra cứu từng sinh viên
st.subheader("3. Tra cứu điểm theo sinh viên")
ten_chon = st.selectbox("Chọn sinh viên:", df["Họ tên"])
thong_tin_sv = df[df["Họ tên"] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", thong_tin_sv["Chuyên cần"])
c2.metric("Giữa kỳ", thong_tin_sv["Giữa kỳ"])
c3.metric("Cuối kỳ", thong_tin_sv["Cuối kỳ"])
c4.metric("Tổng kết", thong_tin_sv["Tổng kết"])
c5.metric("Xếp loại", thong_tin_sv["Xếp loại"])

# 6. Biểu đồ cột điểm tổng kết
st.subheader("4. Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(df["Họ tên"], df["Tổng kết"], color="#4C78A8")
ax.set_title("Điểm tổng kết của 10 sinh viên", fontsize=13, fontweight="bold")
ax.set_xlabel("Sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.6)

for i, v in enumerate(df["Tổng kết"]):
    ax.text(i, v + 0.2, str(v), ha="center", fontsize=9, fontweight="bold")

st.pyplot(fig)

# 7. Thông tin người tạo ở cuối trang (chữ nhỏ)
st.markdown("---")
st.caption("Người tạo ứng dụng: Vũ Hồ Bảo Ngọc - MSSV: 082308007440")
