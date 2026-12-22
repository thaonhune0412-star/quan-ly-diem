import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu (giống Colab)
du_lieu = {
    "Họ và tên":  ["Đặng Huệ Ân", "Lê Tấn Phong", "Nguyễn Bảo Chi", "Trần Trung Dũng", "Đỗ Ngọc Quyên",
                   "Phạm Mai Tâm", "Lê Hoàng Minh", "Đặng Hoàng Nam", "Trần Hoàng Phúc", "Phạm Thùy Trang"],
    "Điểm chuyên cần": [9, 9, 7.5, 10, 8, 7, 9, 8, 9, 10],
    "Điểm giữa kỳ":    [7.5, 8, 6, 9, 7, 6, 8.5, 7, 7, 9],
    "Điểm cuối kỳ":    [7.5, 8, 6.5, 8.8, 7, 5.2, 8.5, 6.4, 7.2, 9.2],
}
df = pd.DataFrame(du_lieu)

# Tính điểm tổng kết
df["Tổng kết"] = (0.2 * df["Điểm chuyên cần"] + 0.3 * df["Điểm giữa kỳ"] + 0.5 * df["Điểm cuối kỳ"]).round(2)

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

# Bảng điểm
st.subheader("Bảng điểm")
bang = df.rename(columns={"Họ và tên": "Họ tên", "Điểm chuyên cần": "Chuyên cần",
                          "Điểm giữa kỳ": "Giữa kỳ", "Điểm cuối kỳ": "Cuối kỳ"})
st.dataframe(bang, hide_index=True)

# Thống kê
st.subheader("Thống kê")
cao_nhat = df.loc[df["Tổng kết"].idxmax()]
thap_nhat = df.loc[df["Tổng kết"].idxmin()]
c1, c2 = st.columns(2)
c1.metric("Điểm trung bình lớp", f"{df['Tổng kết'].mean():.2f}")
c2.metric("Số sinh viên đạt", f"{(df['Tổng kết'] >= 5).sum()}/{len(df)}")
st.success(f"Cao nhất: {cao_nhat['Họ và tên']} ({cao_nhat['Tổng kết']})")
st.warning(f"Thấp nhất: {thap_nhat['Họ và tên']} ({thap_nhat['Tổng kết']})")

# Chọn sinh viên
st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên", df["Họ và tên"])
sv = df[df["Họ và tên"] == ten].iloc[0]
for cot in ["Điểm chuyên cần", "Điểm giữa kỳ", "Điểm cuối kỳ", "Tổng kết", "Xếp loại"]:
    st.write(f"**{cot}:** {sv[cot]}")

# Biểu đồ cột
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(12, 6))
ax.bar(df["Họ và tên"], df["Tổng kết"])
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
st.pyplot(fig)

# Thông tin người tạo
st.markdown(
    "<p style='font-size:12px; color:gray;'>Người tạo: Lê Phương Thảo Như - MSSV: 051308011298</p>",
    unsafe_allow_html=True,
)
