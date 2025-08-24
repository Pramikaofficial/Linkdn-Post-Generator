import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post

# Session state setup
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "users" not in st.session_state:
    st.session_state.users = {"admin": "1234"}
if "signup_mode" not in st.session_state:
    st.session_state.signup_mode = False

# Custom CSS animations & colors
def apply_custom_styles():
    st.markdown("""
    <style>
    @keyframes fadeIn {
        0% {opacity: 0;}
        100% {opacity: 1;}
    }

    .main-title {
        font-size: 40px;
        color: #ff4b4b;
        font-weight: bold;
        text-align: center;
        animation: fadeIn 1.5s ease-in-out;
        padding: 20px 0;
        font-family: 'Segoe UI', sans-serif;
    }

    .sub-text {
        color: #1f77b4;
        font-size: 18px;
        font-style: italic;
        animation: fadeIn 2s ease-in;
    }

    .stButton>button {
        background: linear-gradient(90deg, #ff4b4b, #ff6a00);
        color: white;
        padding: 0.5em 1em;
        font-weight: bold;
        border-radius: 10px;
        font-size: 16px;
        transition: all 0.3s ease-in-out;
    }

    .stButton>button:hover {
        background: linear-gradient(90deg, #1f77b4, #105d88);
        transform: scale(1.05);
    }

    .stTextInput>div>div>input {
        border: 2px solid #ff4b4b;
        border-radius: 8px;
        padding: 10px;
    }

    .stSelectbox>div>div {
        border: 2px solid #ff6a00;
        border-radius: 8px;
    }

    .post-box {
        background-color: #fef3e7;
        padding: 15px;
        border-radius: 10px;
        border-left: 6px solid #ff4b4b;
        font-size: 18px;
        font-family: 'Segoe UI';
        animation: fadeIn 1.5s ease;
    }

    </style>
    """, unsafe_allow_html=True)

# Login form
def login():
    apply_custom_styles()
    st.markdown('<div class="main-title">🔐 Login to LinkedIn Post Generator</div>', unsafe_allow_html=True)

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username in st.session_state.users and st.session_state.users[username] == password:
            st.success("Login successful 🎉")
            st.session_state.logged_in = True
        else:
            st.error("Invalid username or password ❌")

    if st.button("Don't have an account? Sign Up"):
        st.session_state.signup_mode = True

# Sign-up form
def signup():
    apply_custom_styles()
    st.markdown('<div class="main-title">📝 Create a New Account</div>', unsafe_allow_html=True)

    new_username = st.text_input("Choose a Username")
    new_password = st.text_input("Choose a Password", type="password")

    if st.button("Sign Up"):
        if new_username in st.session_state.users:
            st.warning("Username already exists ⚠️")
        elif new_username == "" or new_password == "":
            st.warning("Username and Password cannot be empty")
        else:
            st.session_state.users[new_username] = new_password
            st.success("Account created successfully ✅ Please login.")
            st.session_state.signup_mode = False

    if st.button("Back to Login"):
        st.session_state.signup_mode = False

# Main generator UI
def post_generator_ui():
    apply_custom_styles()
    st.markdown('<div class="main-title">💡 LinkedIn Post Generator: CMS</div>', unsafe_allow_html=True)

    try:
        fs = FewShotPosts()
        tags = fs.get_tags()
    except Exception as e:
        st.error(f"Error loading topics: {e}")
        tags = ["General"]

    length_options = ["Short", "Medium", "Long"]
    language_options = ["English", "Hinglish"]

    st.markdown('<p class="sub-text">Choose your preferences below 👇</p>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        selected_tag = st.selectbox("📌 Topic", options=tags)
    with col2:
        selected_length = st.selectbox("🧾 Length", options=length_options)
    with col3:
        selected_language = st.selectbox("🌐 Language", options=language_options)

    if st.button("🚀 Generate Post"):
        post = generate_post(selected_length, selected_language, selected_tag)
        st.markdown(f"<div class='post-box'>{post}</div>", unsafe_allow_html=True)

    st.markdown("---")
    if st.button("🔓 Logout"):
        st.session_state.logged_in = False
        st.experimental_rerun()

# Main controller
def main():
    st.set_page_config(page_title="LinkedIn Post Generator", layout="wide")
    if st.session_state.logged_in:
        post_generator_ui()
    elif st.session_state.signup_mode:
        signup()
    else:
        login()

if __name__ == "__main__":
    main()
