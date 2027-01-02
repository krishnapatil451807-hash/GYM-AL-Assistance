import streamlit as st
from services.persistence.exercise_repository import get_or_create_user
from services.persistence.exercise_repository import authenticate_user

def render_login_wall():
    if st.session_state.get("authenticated") and st.session_state.get("username"):
        return True

    st.markdown("""
    <style>

    .stApp {
        background: linear-gradient(
            135deg,
            #090909 0%,
            #171717 55%,
            #24200d 100%
        );
        color: #ffffff;
    }

    .gym-title {
        text-align: center;
        color: #FFD700;
        font-size: clamp(20px, 3vw, 32px);
        font-weight: 800;
        white-space: nowrap;
        letter-spacing: 1px;
        margin-bottom: 8px;
    }

    .gym-subtitle {
        text-align: center;
        color: #bdbdbd;
        font-size: 13px;
        margin-bottom: 10px;
    }

    /* Login button */
    div.stFormSubmitButton > button {
        background: linear-gradient(
            90deg,
            #FFD700,
            #FACC15
        );
        color: #111111;
        border: none;
        border-radius: 10px;
        font-weight: 700;
        transition: 0.3s;
    }

    div.stFormSubmitButton > button:hover {
        background: #EAB308;
        color: #000000;
        transform: translateY(-2px);
    }

    /* Input fields */
    div[data-baseweb="input"] {
        border-radius: 10px;
    }

    /* Form card */
    div[data-testid="stForm"] {
        background: rgba(24, 24, 24, 0.95);
        border: 1px solid #4a3f12;
        border-radius: 14px;
        padding: 12px 18px;
    }

    </style>
    """, unsafe_allow_html=True)

    # Centered layout
    left, center, right = st.columns([1, 3, 1])

    with center:

        st.markdown(
            '<div class="gym-title"> AI GYM TRAINER</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="gym-subtitle">'
            'Your Smart Fitness Companion'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown("### Let's Go")
        st.caption("Enter your details to start your workout.")

        with st.form("login_form"):

            username = st.text_input(
                "Username",
                placeholder="Enter your username"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            submit_button = st.form_submit_button(
                "START WORKOUT",
                width="stretch"
            )

        if submit_button:

            if not username.strip():
                st.error("Please enter your username.")
                return False

            if not password.strip():
                st.error("Please enter your password.")
                return False

            user = authenticate_user(username.strip(), password)

            if user is None:
                st.error("Incorrect password for this username.")
                return False
            st.session_state["username"] = user["username"]
            st.session_state["user_id"] = user["id"]
            st.session_state["authenticated"] = True

            st.rerun()

        st.markdown(
            """
            <p style="
                text-align:center;
                color:#a3a3a3;
                margin-top:25px;
                font-size:13px;
            ">
                TRAIN SMART • STAY STRONG • BE CONSISTENT
            </p>
            """,
            unsafe_allow_html=True
        )

    return False