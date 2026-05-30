import streamlit as st
import streamlit.components.v1 as components

# =========================

# إعدادات الصفحة

# =========================

st.set_page_config(
page_title="إدارة الصيدلة",
page_icon="🏥",
layout="wide"
)

# =========================

# بيانات الشيتات

# =========================

sheets = {


"📦 إقليم شمال الصعيد": {
    "type": "مخازن",
    "url": "https://docs.google.com/spreadsheets/d/1uixlDSr9m0enQc7Ei83UmbM-Fa3cgzdldUbxUfLS29c/edit?gid=0"
},

"📦 مخزن بني سويف": {
    "type": "مخازن",
    "url": "https://docs.google.com/spreadsheets/d/1uixlDSr9m0enQc7Ei83UmbM-Fa3cgzdldUbxUfLS29c/edit?gid=262292532"
},

"📦 مخزن الفيوم": {
    "type": "مخازن",
    "url": "https://docs.google.com/spreadsheets/d/1uixlDSr9m0enQc7Ei83UmbM-Fa3cgzdldUbxUfLS29c/edit?gid=1121746842"
},

"📦 مخزن المنيا": {
    "type": "مخازن",
    "url": "https://docs.google.com/spreadsheets/d/1uixlDSr9m0enQc7Ei83UmbM-Fa3cgzdldUbxUfLS29c/edit?gid=2082611989"
},

"🚑 سيارات بني سويف": {
    "type": "سيارات",
    "url": "https://docs.google.com/spreadsheets/d/1bhs95SUc67Ix0_CNQCjhxJPdhlr4E2obuvv2fBGTYBI/edit?gid=0"
},

"🚑 سيارات الفيوم": {
    "type": "سيارات",
    "url": "https://docs.google.com/spreadsheets/d/1bhs95SUc67Ix0_CNQCjhxJPdhlr4E2obuvv2fBGTYBI/edit?gid=347818503"
},

"🚑 سيارات المنيا": {
    "type": "سيارات",
    "url": "https://docs.google.com/spreadsheets/d/1bhs95SUc67Ix0_CNQCjhxJPdhlr4E2obuvv2fBGTYBI/edit?gid=1335691262"
}


}

# =========================

# العنوان الرئيسي

# =========================

st.title("🏥 إدارة الصيدلة")
st.subheader("متابعة أرصدة الأدوية والمستلزمات الطبية")

# =========================

# القائمة الجانبية

# =========================

st.sidebar.title("التنقل")

selected_sheet = st.sidebar.selectbox(
"اختر المحافظة أو الإقليم",
list(sheets.keys())
)

sheet_url = sheets[selected_sheet]["url"]

# =========================

# مؤشرات سريعة

# =========================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("المحافظات", "3")

with col2:
    st.metric("المخازن", "4")

with col3:
    st.metric("السيارات", "3")

with col4:
    st.metric("الحالة", "نشط")

st.divider()

# =========================

# اسم الشيت المختار

# =========================

st.header(selected_sheet)

# =========================

# أزرار التحكم

# =========================

col1, col2 = st.columns(2)

with col1:
    st.link_button(
    "📝 Google Sheet فتح",
    sheet_url,
    use_container_width=True
    )

with col2:
    show_sheet = st.toggle(
    "📄 عرض الشيت داخل النظام",
    value=True
    )

# =========================

# عرض الشيت

# =========================

if show_sheet:
    
    embed_url = sheet_url.replace(
        "/edit?gid=",
        "/preview?gid="
    )

    st.divider()

    st.subheader("عرض البيانات")

    components.iframe(
        embed_url,
        height=900,
        scrolling=True
    )

# =========================

# Footer

# =========================

st.divider()

st.caption("Pharmacy Operations Dashboard v1.0")
