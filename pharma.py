import streamlit as st

st.set_page_config(
    page_title="إدارة الصيدلة",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 إدارة الصيدلة")
st.subheader("متابعة أرصدة الأدوية بالمخازن والسيارات")

tab1, tab2 = st.tabs(["📦 أرصدة المخازن", "🚑 أرصدة السيارات"])

with tab1:

    col1, col2 = st.columns(2)

    with col1:
        st.link_button(
            "📦 إقليم شمال الصعيد",
            "https://docs.google.com/spreadsheets/d/1uixlDSr9m0enQc7Ei83UmbM-Fa3cgzdldUbxUfLS29c/edit?gid=0#gid=0",
            use_container_width=True
        )

        st.link_button(
            "📦 محافظة الفيوم",
            "https://docs.google.com/spreadsheets/d/1uixlDSr9m0enQc7Ei83UmbM-Fa3cgzdldUbxUfLS29c/edit?gid=1121746842#gid=1121746842",
            use_container_width=True
        )

    with col2:
        st.link_button(
            "📦 محافظة بني سويف",
            "https://docs.google.com/spreadsheets/d/1uixlDSr9m0enQc7Ei83UmbM-Fa3cgzdldUbxUfLS29c/edit?gid=262292532#gid=262292532",
            use_container_width=True
        )

        st.link_button(
            "📦 محافظة المنيا",
            "https://docs.google.com/spreadsheets/d/1uixlDSr9m0enQc7Ei83UmbM-Fa3cgzdldUbxUfLS29c/edit?gid=2082611989#gid=2082611989",
            use_container_width=True
        )

with tab2:

    col1, col2 = st.columns(2)

    with col1:
        st.link_button(
            "🚑 سيارات بني سويف",
            "https://docs.google.com/spreadsheets/d/1bhs95SUc67Ix0_CNQCjhxJPdhlr4E2obuvv2fBGTYBI/edit?gid=0#gid=0",
            use_container_width=True
        )

        st.link_button(
            "🚑 سيارات الفيوم",
            "https://docs.google.com/spreadsheets/d/1bhs95SUc67Ix0_CNQCjhxJPdhlr4E2obuvv2fBGTYBI/edit?gid=347818503#gid=347818503",
            use_container_width=True
        )

    with col2:
        st.link_button(
            "🚑 سيارات المنيا",
            "https://docs.google.com/spreadsheets/d/1bhs95SUc67Ix0_CNQCjhxJPdhlr4E2obuvv2fBGTYBI/edit?gid=1335691262#gid=1335691262",
            use_container_width=True
        )