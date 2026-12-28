import streamlit as st


def render_login_wall():

    st.title("AI Real-time GYM Trainer")
    st.markdown("### Welcome! Please login to start.")

    with st.form("login_form", clear_on_submit=False):

        username = st.text_input(
            "Username",
            placeholder="Enter username"
        )

        password = st.text_input(
            "Password",
            placeholder="Enter password",
            type="password"
        )

        submit_button = st.form_submit_button(
            "Login",
            use_container_width=True
        )

    if submit_button:

        if not username.strip():
            st.error("Username cannot be empty.")
            return False

        if not password:
            st.error("Password cannot be empty.")
            return False

        if username == "admin" and password == "admin123":

            st.session_state["user_id"] = username
            st.session_state["username"] = username
            st.session_state["authenticated"] = True

            st.success("Login successful!")
            st.rerun()

        else:
            st.error("Invalid username or password.")

    return False