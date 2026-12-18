#สามารถเปลี่ยนชื่อไฟล์ได้ ตรงคำว่า stockapp แต่จะต้องตรงกับด้านล่าง
import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="INVENTORY STOCK SYSTEM",
    page_icon="📦"
)

#กำหนดราคาสินค้าต่อหน่วย (หรือต้นทุนต่อหน่วย)
prices = {
    "สินค้า A (ขนาดเล็ก)": 150,
    "สินค้า B (ขนาดกลาง)": 350,
    "สินค้า C (ขนาดใหญ่)": 750
}

#แสดงหัวข้อเว็บไซต์
st.title("📦 INVENTORY STOCK SYSTEM")
st.write("ระบบจัดการคลังสินค้าและเช็กสต๊อกร้านค้า")

st.divider()

#แสดงรายการสินค้าในคลัง
st.subheader("รายการสินค้าในคลัง")
col1, col2, col3 = st.columns(3)
with col1:
    st.info("สินค้า A (ขนาดเล็ก)")
    st.write("150 บาท / ชิ้น")

with col2:
    st.info("สินค้า B (ขนาดกลาง)")
    st.write("350 บาท / ชิ้น")

with col3:
    st.info("สินค้า C (ขนาดใหญ่)")
    st.write("750 บาท / ชิ้น")

st.divider()

#แบบฟอร์มเช็กสต๊อก/เบิก-รับสินค้า
st.subheader("แบบฟอร์มเช็กสต๊อกสินค้า")
name = st.text_input("ชื่อผู้บันทึก / พนักงาน")
product = st.selectbox(
    "เลือกประเภทสินค้า",
    ["สินค้า A (ขนาดเล็ก)", "สินค้า B (ขนาดกลาง)", "สินค้า C (ขนาดใหญ่)"]
)
quantity = st.number_input(
    "จำนวนสินค้า (ชิ้น)",
    min_value=1,
    max_value=100,
    value=1
)

#คำนวณมูลค่าสินค้า
price = prices[product]
total = price * quantity

st.write("ราคาต่อชิ้น: ", price, "บาท")
st.write("จำนวน: ", quantity, "ชิ้น")
st.subheader(f"มูลค่ารวม {total:,} บาท")
st.divider()

#การยืนยันการบันทึกสต๊อก
if st.button("ยืนยันการบันทึก"):
    if name == "":
        st.error("กรุณากรอกชื่อผู้บันทึก")
    else:
        st.success("บันทึกข้อมูลสต๊อกเรียบร้อยแล้ว!")

        st.subheader("สรุปรายการคลังสินค้า")

        st.write("ผู้บันทึก:", name)
        st.write("รายการสินค้า:", product)
        st.write("จำนวน:", quantity, "ชิ้น")
        st.write("ราคาต่อชิ้น:", price, "บาท")

        st.success(f"มูลค่าสต๊อกรวม {total:,} บาท")
        st.caption("INVENTORY STOCK SYSTEM")
