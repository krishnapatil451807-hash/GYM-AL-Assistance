import streamlit as st
from services.state.session_defaults import initial_session_defaults
from services.auth.login_wall import render_login_wall

def main():
    st.set_page_config(
        page_icon="🏋️",
        page_title="AI Real-time GYM Coach",
        initial_sidebar_state="expanded",
        layout="centered"
    )
    if not render_login_wall():
        return 

    initial_session_defaults()

    workout_started = st.session_state.get("workout_started", False)
    with st.sidebar:
        st.title("Apna AI Coach")

        if st.session_state.get("username"):
            st.caption(f"Login as {st.session_state.username}")

        st.divider()


    

if __name__=="__main__":
    main()