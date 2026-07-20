import streamlit as st
import api_client as api

# Configure Streamlit page
st.set_page_config(page_title="EDUMap", layout="wide")

# ---------------- Custom CSS Redesign ----------------
def inject_custom_css():
    st.markdown(
        """
        <style>
        /* Import Outfit and Inter fonts from Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;500;600;700;800&display=swap');
        
        /* Apply font rules globally */
        html, body, .stApp, p, input, select, textarea {
            font-family: 'Inter', sans-serif !important;
        }
        button, span {
            font-family: 'Inter', sans-serif;
        }
        /* Ensure Material Symbols are not overridden */
        [data-testid="stIconMaterial"], .material-icons, [class*="MaterialSymbols"] {
            font-family: 'Material Symbols Outlined', 'Material Symbols Rounded', 'Material Symbols Sharp', 'Material Icons' !important;
        }
        h1, h2, h3, h4, h5, h6, .sidebar-header {
            font-family: 'Outfit', sans-serif !important;
        }
        
        /* Global app background - Soft violet-gray tone matching sample */
        .stApp {
            background-color: #F4F3F8 !important;
        }
        
        /* Sidebar container override - White background with soft rounded edges and shadow */
        section[data-testid="stSidebar"] {
            background-color: #FFFFFF !important;
            border-right: 1px solid #EAE6F3 !important;
            padding-top: 2rem !important;
            box-shadow: 4px 0 15px 0 rgba(142, 133, 168, 0.04) !important;
        }
        
        /* Sidebar custom header and subtitle */
        .sidebar-header {
            font-size: 1.8rem;
            font-weight: 800;
            color: #4C3A69; /* Dark violet */
            margin-bottom: 2px;
        }
        .sidebar-subtitle {
            font-size: 0.9rem;
            color: #8E85A8; /* Lavender gray */
            margin-bottom: 10px;
            font-weight: 500;
        }
        
        /* Sidebar buttons custom styling - Soft rounded items */
        div[data-testid="stSidebarContent"] div.stButton > button {
            border-radius: 12px !important;
            border: 1px solid transparent !important;
            background-color: transparent !important;
            color: #5C5275 !important;
            padding: 10px 16px !important;
            text-align: left !important;
            font-size: 0.95rem !important;
            font-weight: 500 !important;
            margin-bottom: 6px !important;
            display: block !important;
            width: 100% !important;
            transition: all 0.25s ease !important;
        }
        div[data-testid="stSidebarContent"] div.stButton > button:hover {
            background-color: #F0ECFA !important;
            color: #7C3AED !important;
            border-color: #E1D8FA !important;
        }
        
        /* Sidebar Sign Out button style */
        .sign-out-btn > button {
            border-color: transparent !important;
            background-color: transparent !important;
            color: #EF4444 !important;
            font-weight: 500 !important;
        }
        .sign-out-btn > button:hover {
            background-color: #FEF2F2 !important;
            border-color: #FEE2E2 !important;
            color: #DC2626 !important;
        }
        
        /* FORCE white background and dark text on ALL inputs, select boxes, and textareas */
        input, textarea, select {
            background-color: #FFFFFF !important;
            color: #332B45 !important;
            background: #FFFFFF !important;
        }
        
        /* Force white backgrounds for custom styling container boxes in all states */
        div[data-baseweb="input"], 
        div[data-baseweb="input"] > div,
        div[data-baseweb="input"] input,
        div[data-baseweb="textarea"],
        div[data-baseweb="textarea"] > div,
        div[data-baseweb="textarea"] textarea,
        div[data-baseweb="select"],
        div[data-baseweb="select"] > div,
        div[data-baseweb="select"] select,
        div[role="listbox"],
        div[data-baseweb="select"] div,
        .stTextInput input,
        .stTextArea textarea,
        .stSelectbox select,
        .stNumberInput input,
        div[data-testid="stChatInput"],
        div[data-testid="stChatInput"] textarea,
        div[data-testid="stTextInput"],
        div[data-testid="stTextInput"] > div,
        div[data-testid="stTextInput"] > div > div,
        div[data-testid="stTextInput"] input,
        div[data-testid="stNumberInput"],
        div[data-testid="stNumberInput"] > div,
        div[data-testid="stNumberInput"] > div > div,
        div[data-testid="stNumberInput"] input,
        div[data-testid="stTextArea"],
        div[data-testid="stTextArea"] > div,
        div[data-testid="stTextArea"] > div > div,
        div[data-testid="stTextArea"] textarea,
        div[data-testid="stSelectbox"],
        div[data-testid="stSelectbox"] > div,
        div[data-testid="stSelectbox"] > div > div,
        div[data-testid="stSelectbox"] select {
            background-color: #FFFFFF !important;
            color: #332B45 !important;
            background: #FFFFFF !important;
        }

        /* Style placeholder texts to look elegant and ensure readability */
        ::placeholder,
        input::placeholder,
        textarea::placeholder {
            color: #8E85A8 !important;
            opacity: 1 !important;
        }
        
        :-ms-input-placeholder {
            color: #8E85A8 !important;
        }
        
        ::-ms-input-placeholder {
            color: #8E85A8 !important;
        }

        /* Prevent auto-fill background overrides from browser */
        input:-webkit-autofill,
        input:-webkit-autofill:hover, 
        input:-webkit-autofill:focus,
        textarea:-webkit-autofill,
        textarea:-webkit-autofill:hover,
        textarea:-webkit-autofill:focus,
        select:-webkit-autofill,
        select:-webkit-autofill:hover,
        select:-webkit-autofill:focus {
            -webkit-text-fill-color: #332B45 !important;
            -webkit-box-shadow: 0 0 0px 1000px #FFFFFF inset !important;
            transition: background-color 5000s ease-in-out 0s !important;
        }
        
        /* Input and form box border aesthetics */
        div[data-baseweb="input"], div[data-baseweb="select"], div[data-baseweb="textarea"] {
            border-radius: 12px !important;
            border: 1px solid #EAE6F3 !important;
            box-shadow: 0 2px 4px 0 rgba(142, 133, 168, 0.02) !important;
            transition: all 0.2s ease !important;
        }
        div[data-baseweb="input"]:focus-within, div[data-baseweb="select"]:focus-within, div[data-baseweb="textarea"]:focus-within {
            border-color: #907CDE !important;
            box-shadow: 0 0 0 3px rgba(144, 124, 222, 0.15) !important;
        }
        
        /* Standard action buttons */
        div.stButton > button {
            border-radius: 12px !important;
            border: 1px solid #EAE6F3 !important;
            background-color: #FFFFFF !important;
            color: #5C5275 !important;
            font-weight: 600 !important;
            padding: 10px 20px !important;
            transition: all 0.2s ease !important;
            box-shadow: 0 2px 4px 0 rgba(142, 133, 168, 0.03) !important;
            width: 100% !important;
        }
        div.stButton > button:hover {
            border-color: #7C3AED !important;
            color: #7C3AED !important;
            background-color: #FFFFFF !important;
            box-shadow: 0 4px 10px rgba(124, 58, 237, 0.08) !important;
        }
        
        /* Primary buttons (Purple theme matching header highlights) */
        .primary-btn button, button[data-testid="stFormSubmitButton"] {
            background-color: #7C3AED !important;
            color: #FFFFFF !important;
            border-color: #7C3AED !important;
            box-shadow: 0 4px 12px rgba(124, 58, 237, 0.15) !important;
        }
        .primary-btn button:hover, button[data-testid="stFormSubmitButton"]:hover {
            background-color: #6D28D9 !important;
            border-color: #6D28D9 !important;
            color: #FFFFFF !important;
            box-shadow: 0 8px 16px rgba(109, 40, 217, 0.25) !important;
        }

        /* Style the secondary form submit button inside the second column */
        div[data-testid="column"]:nth-of-type(2) button[data-testid="stFormSubmitButton"] {
            background-color: #FFFFFF !important;
            color: #7C3AED !important;
            border-color: #EAE6F3 !important;
            box-shadow: none !important;
        }
        div[data-testid="column"]:nth-of-type(2) button[data-testid="stFormSubmitButton"]:hover {
            background-color: #F0ECFA !important;
            color: #7C3AED !important;
            border-color: #E1D8FA !important;
        }
        
        /* Forms styling - Styled as White Rounded Panels with max width for organization */
        form[data-testid="stForm"] {
            background-color: #FFFFFF !important;
            border: 1px solid #EAE6F3 !important;
            border-radius: 24px !important;
            padding: 35px !important;
            box-shadow: 0 10px 30px rgba(142, 133, 168, 0.05) !important;
            max-width: 550px !important;
            margin: 0 auto !important;
        }
        
        /* Dashboard custom panel cards matching the pastel tones of the sample image */
        .card {
            border-radius: 24px !important;
            padding: 26px !important;
            margin-bottom: 20px !important;
            min-height: 135px !important;
            border-width: 1px !important;
            border-style: solid !important;
            box-shadow: 0 4px 10px rgba(142, 133, 168, 0.03) !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }
        .card:hover {
            transform: translateY(-4px) !important;
            box-shadow: 0 12px 24px rgba(142, 133, 168, 0.08) !important;
        }
        .card h3 {
            font-size: 1.25rem !important;
            font-weight: 700 !important;
            margin: 0 0 8px 0 !important;
        }
        .card p {
            margin: 0 !important;
            font-size: 0.95rem !important;
            line-height: 1.55 !important;
        }
        
        /* Pale lavender/pink Card - History style from sample */
        .card-blue {
            background: #FAF0FB !important;
            border-color: #F4DEF7 !important;
        }
        .card-blue h3 {
            color: #B070BE !important;
        }
        .card-blue p {
            color: #703D7A !important;
        }
        
        /* Pale mint/teal Card - Geography style from sample */
        .card-green {
            background: #EDF9F8 !important;
            border-color: #D4F1EE !important;
        }
        .card-green h3 {
            color: #4EA59B !important;
        }
        .card-green p {
            color: #2F6A62 !important;
        }
        
        /* Pale sand/beige Card - Progress style from sample */
        .card-yellow {
            background: #FAF6F0 !important;
            border-color: #EFE8DE !important;
        }
        .card-yellow h3 {
            color: #B79C75 !important;
        }
        .card-yellow p {
            color: #786141 !important;
        }
        
        /* Pale orange/amber Card - Biology style from sample */
        .card-blue-alt {
            background: #FAF6EE !important;
            border-color: #F4EADA !important;
        }
        .card-blue-alt h3 {
            color: #C99B49 !important;
        }
        .card-blue-alt p {
            color: #8A6529 !important;
        }
        
        /* Metric widget styling - White boxes */
        div[data-testid="stMetric"] {
            background-color: #FFFFFF !important;
            border: 1px solid #EAE6F3 !important;
            border-radius: 16px !important;
            padding: 18px 22px !important;
            box-shadow: 0 4px 10px rgba(142, 133, 168, 0.02) !important;
        }
        div[data-testid="stMetricLabel"] {
            color: #8E85A8 !important;
            font-size: 0.85rem !important;
            text-transform: uppercase !important;
            letter-spacing: 0.05em !important;
            font-weight: 600 !important;
        }
        div[data-testid="stMetricValue"] {
            color: #332B45 !important;
            font-size: 1.8rem !important;
            font-weight: 700 !important;
            margin-top: 4px !important;
        }
        
        /* Custom footer layout */
        .footer {
            text-align: center;
            color: #9E96B5;
            font-size: 0.85rem;
            margin-top: 40px;
            padding-top: 15px;
            border-top: 1px solid #EAE6F3;
        }
        
        /* Chat guidance instructions card */
        .chatbot-guidance {
            background: linear-gradient(135deg, #FAF9FD 0%, #F5F3FA 100%) !important;
            padding: 24px !important;
            border-radius: 20px !important;
            border: 1px solid #EAE6F3 !important;
            margin-bottom: 25px !important;
        }
        .chatbot-guidance p {
            font-weight: 700;
            color: #4C3A69;
            font-size: 1.05rem;
            margin-bottom: 12px;
        }
        .chatbot-guidance ul {
            display: grid !important;
            grid-template-columns: repeat(2, 1fr) !important;
            gap: 10px !important;
            list-style-type: none !important;
            padding-left: 0 !important;
            margin: 0 !important;
        }
        .chatbot-guidance li {
            background-color: #FFFFFF !important;
            border: 1px solid #EAE6F3 !important;
            padding: 12px 16px !important;
            border-radius: 12px !important;
            font-size: 0.95rem !important;
            color: #5C5275 !important;
            font-weight: 500 !important;
            box-shadow: 0 2px 4px rgba(142, 133, 168, 0.02) !important;
        }
        
        /* NATIVE Streamlit Chat Message Bubble Styles */
        div[data-testid="stChatMessage"] {
            background-color: transparent !important;
            border: none !important;
            padding: 0 !important;
        }
        
        /* User bubble - Pale Purple */
        div[data-testid="stChatMessage"]:has(svg[data-testid="stChatMessageAvatarUser"]),
        div[data-testid="stChatMessage"][data-test-role="user"] {
            background-color: #F0ECFA !important;
            border: 1px solid #E1D8FA !important;
            border-radius: 20px 20px 0 20px !important;
            padding: 14px 20px !important;
            margin-bottom: 12px !important;
            color: #4C3A69 !important;
            max-width: 75% !important;
            margin-left: auto !important;
        }
        
        /* Assistant bubble - White with subtle lavender border */
        div[data-testid="stChatMessage"]:has(svg[data-testid="stChatMessageAvatarAssistant"]),
        div[data-testid="stChatMessage"][data-test-role="assistant"] {
            background-color: #FFFFFF !important;
            border: 1px solid #EAE6F3 !important;
            border-radius: 20px 20px 20px 0 !important;
            padding: 14px 20px !important;
            margin-bottom: 12px !important;
            color: #332B45 !important;
            max-width: 75% !important;
        }

        /* Format avatars properly */
        div[data-testid="stChatMessageAvatar"] {
            background-color: transparent !important;
            border: none !important;
        }
        
        /* Document Item & List */
        .document-list {
            display: flex !important;
            flex-direction: column !important;
            gap: 10px !important;
            margin-top: 15px !important;
        }
        .document-item {
            background-color: #FFFFFF !important;
            border: 1px solid #EAE6F3 !important;
            border-radius: 14px !important;
            padding: 14px 18px !important;
            display: flex !important;
            align-items: center !important;
            gap: 14px !important;
            box-shadow: 0 2px 4px rgba(142, 133, 168, 0.02) !important;
        }
        .doc-icon {
            font-size: 1.5rem !important;
        }
        .doc-info {
            display: flex !important;
            flex-direction: column !important;
            gap: 2px !important;
        }
        .doc-name {
            font-weight: 600 !important;
            color: #332B45 !important;
            font-size: 0.95rem !important;
        }
        .doc-date {
            font-size: 0.8rem !important;
            color: #8E85A8 !important;
        }
        
        /* Roadmap and custom border containers */
        div[data-testid="stElementContainer"] > div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #FFFFFF !important;
            border: 1px solid #EAE6F3 !important;
            border-radius: 24px !important;
            padding: 30px !important;
            box-shadow: 0 10px 30px rgba(142, 133, 168, 0.05) !important;
        }
        
        /* Style the chat input bar and texting area to be clean and white */
        div[data-testid="stChatInput"] {
            background-color: #FFFFFF !important;
            border: 1px solid #EAE6F3 !important;
            border-radius: 16px !important;
            box-shadow: 0 4px 15px rgba(142, 133, 168, 0.04) !important;
            padding: 6px !important;
        }
        div[data-testid="stChatInput"] textarea {
            background-color: #FFFFFF !important;
            color: #332B45 !important;
            border: none !important;
            font-size: 0.98rem !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

# Inject the custom styling sheet
inject_custom_css()

# ---------------- Session State Defaults ----------------
defaults = {
    "page": "login",
    "auth_mode": "login",  # "login" or "register"
    "token": None,
    "user_name": None,
    "profile": None,
    "roadmap": None,
    "chat_messages": [],
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------------- Navigation Helpers (Clean State Changes) ----------------
def go_to_dashboard():
    st.session_state.page = "dashboard"


def go_to_login():
    st.session_state.page = "login"
    st.session_state.auth_mode = "login"
    st.session_state.token = None
    st.session_state.user_name = None
    st.session_state.profile = None
    st.session_state.roadmap = None
    st.session_state.chat_messages = []


def go_to_profile():
    st.session_state.page = "profile"


def go_to_roadmap():
    st.session_state.page = "roadmap"


def go_to_chatbot():
    st.session_state.page = "chatbot"


def go_to_files():
    st.session_state.page = "files"


def show_nav():
    # Styled sidebar header
    st.sidebar.markdown(
        """
        <div class="sidebar-header">🎓 EDUMap</div>
        <div class="sidebar-subtitle">Career Guidance Platform</div>
        <hr style="margin-top: 0; margin-bottom: 15px; border-color: #EAE6F3;">
        """, 
        unsafe_allow_html=True
    )
    if st.session_state.user_name:
        st.sidebar.caption(f"Signed in as **{st.session_state.user_name}**")
        st.sidebar.markdown("<br>", unsafe_allow_html=True)
        
    st.sidebar.button("🏠 Dashboard", on_click=go_to_dashboard)
    st.sidebar.button("👤 Profile", on_click=go_to_profile)
    st.sidebar.button("🗺️ Career Roadmap", on_click=go_to_roadmap)
    st.sidebar.button("📁 Documents", on_click=go_to_files)
    st.sidebar.button("🌐 Career Assistant", on_click=go_to_chatbot)
    
    st.sidebar.markdown("<br><hr style='border-color: #EAE6F3;'><br>", unsafe_allow_html=True)
    
    # Red colored Sign Out button wrapped in div
    st.sidebar.markdown('<div class="sign-out-btn">', unsafe_allow_html=True)
    st.sidebar.button("🚪 Sign Out", on_click=go_to_login)
    st.sidebar.markdown('</div>', unsafe_allow_html=True)


def require_auth() -> bool:
    """Guard for pages that need a logged-in user. Redirects to login if missing."""
    if not st.session_state.token:
        st.warning("Please log in first.")
        go_to_login()
        return False
    return True


# =================================================================
# LOGIN / REGISTER PAGE
# =================================================================
if st.session_state.page == "login":
    # Form layout centering using columns
    col_left, col_mid, col_right = st.columns([1, 1.5, 1])
    
    with col_mid:
        if st.session_state.auth_mode == "login":
            # Using st.form to enable pressing Enter to login automatically
            with st.form("login_form", clear_on_submit=False):
                # Header inside the Form
                st.markdown(
                    """
                    <div style="text-align: center; margin-bottom: 30px;">
                        <span style="font-size: 3rem;">🎓</span>
                        <h1 style="font-size: 2.6rem; font-weight: 800; color: #7C3AED; margin: 10px 0 0 0;">EDUMap</h1>
                        <p style="font-size: 1rem; color: #8E85A8; margin-top: 5px; margin-bottom: 0;">AI-Powered Educational Guidance</p>
                        <div style="font-size: 1.15rem; font-weight: 600; color: #4C3A69; margin-top: 20px;">
                            Discover Careers, Courses & Opportunities
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
                # Form inputs for Login
                email = st.text_input("📧 Email Address", placeholder="Enter your email address", key="login_email")
                password = st.text_input("🔒 Password", type="password", placeholder="Enter your password", key="login_password")
                
                st.markdown("<br>", unsafe_allow_html=True)
                col1, col2 = st.columns(2)
                with col1:
                    login_btn = st.form_submit_button("Login")
                with col2:
                    create_btn = st.form_submit_button("Create Account")
                    
                if login_btn:
                    if not email or not password:
                        st.error("Please enter both email and password.")
                    else:
                        resp = api.login(email, password)
                        if resp.status_code == 200:
                            st.session_state.token = resp.json()["access_token"]
                            st.session_state.user_name = email
                            go_to_dashboard()
                        else:
                            try:
                                detail = resp.json().get("detail", "Login failed.")
                            except ValueError:
                                detail = f"Login failed.\nStatus: {resp.status_code}\nResponse: {resp.text}"
                            st.error(detail)
                elif create_btn:
                    st.session_state.auth_mode = "register"
        else:
            # Using st.form for register page
            with st.form("register_form", clear_on_submit=False):
                # Header inside the Form
                st.markdown(
                    """
                    <div style="text-align: center; margin-bottom: 30px;">
                        <span style="font-size: 3rem;">🎓</span>
                        <h1 style="font-size: 2.6rem; font-weight: 800; color: #7C3AED; margin: 10px 0 0 0;">EDUMap</h1>
                        <p style="font-size: 1rem; color: #8E85A8; margin-top: 5px; margin-bottom: 0;">Create Your Account</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
                # Form inputs for registration
                name = st.text_input("👤 Full Name", placeholder="Enter your full name", key="register_name")
                reg_email = st.text_input("📧 Email Address", placeholder="Enter your email address", key="register_email")
                reg_password = st.text_input("🔒 Password", type="password", placeholder="Enter your password", key="register_password")
                
                st.markdown("<br>", unsafe_allow_html=True)
                col1, col2 = st.columns(2)
                with col1:
                    create_btn = st.form_submit_button("Create Account")
                with col2:
                    back_btn = st.form_submit_button("Back to Login")
                    
                if create_btn:
                    if not name or not reg_email or not reg_password:
                        st.error("Please fill in all fields.")
                    else:
                        resp = api.register(name, reg_email, reg_password)
                        if resp.status_code == 201:
                            st.success("Account created! Please log in.")
                            st.session_state.auth_mode = "login"
                        else:
                            try:
                                data = resp.json()
                                detail = data.get("detail", "Registration failed.")
                            except ValueError:
                                detail = resp.text or "Registration failed."
                            st.error(detail)
                elif back_btn:
                    st.session_state.auth_mode = "login"
        
        # Centered Footer
        st.markdown(
            """
            <div class="footer" style="text-align: center; margin-top: 30px;">
                EDUMap © 2026 | AI-Powered Educational Guidance
            </div>
            """,
            unsafe_allow_html=True
        )


# =================================================================
# DASHBOARD PAGE
# =================================================================
elif st.session_state.page == "dashboard":
    if require_auth():
        show_nav()
        
        # Header
        st.markdown(
            """
            <div style="text-align: left; margin-bottom: 15px;">
                <h1 style="font-size: 2.5rem; font-weight: 800; color: #4C3A69; margin: 0;">
                    🎓 EDUMap Dashboard
                </h1>
                <h3 style="font-size: 1.5rem; font-weight: 600; color: #5C5275; margin-top: 10px; margin-bottom: 5px;">
                    Welcome to EDUMap
                </h3>
                <p style="font-size: 1.05rem; color: #8E85A8; margin-top: 0; margin-bottom: 25px;">
                    Explore educational resources, career opportunities, skill development pathways, and AI-powered guidance.
                </p>
            </div>
            <hr style="border-color: #EAE6F3; margin-bottom: 25px;">
            """,
            unsafe_allow_html=True
        )
        
        # 2x2 grid of custom cards
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(
                """
                <div class="card card-blue">
                    <h3>📚 Learning Resources</h3>
                    <p>Access study materials, online courses, certifications, and academic guidance.</p>
                </div>
                """,
                unsafe_allow_html=True
            )
        with col2:
            st.markdown(
                """
                <div class="card card-green">
                    <h3>💼 Career Opportunities</h3>
                    <p>Discover internships, career paths, and industry opportunities.</p>
                </div>
                """,
                unsafe_allow_html=True
            )
            
        col3, col4 = st.columns(2)
        with col3:
            st.markdown(
                """
                <div class="card card-yellow">
                    <h3>🎯 Skill Development</h3>
                    <p>Learn industry-relevant skills and build a strong professional profile.</p>
                </div>
                """,
                unsafe_allow_html=True
            )
        with col4:
            st.markdown(
                """
                <div class="card card-blue-alt">
                    <h3>🌐 AI Career Assistant</h3>
                    <p>Get personalized guidance based on your interests and goals.</p>
                </div>
                """,
                unsafe_allow_html=True
            )
            
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<h3 style='font-size: 1.6rem; font-weight: 700; color: #4C3A69; margin-bottom: 15px;'>Your Stats</h3>", unsafe_allow_html=True)
        
        col_m1, col_m2, col_m3 = st.columns(3)
        with col_m1:
            st.metric("Profile Status", "Complete" if st.session_state.profile else "Not set")
        with col_m2:
            st.metric("Roadmap Status", "Generated" if st.session_state.roadmap else "Not generated")
        with col_m3:
            st.metric("Chat Messages Count", len(st.session_state.chat_messages))
            
        # Footer
        st.markdown(
            """
            <div class="footer">
                EDUMap © 2026 | AI-Powered Educational Guidance
            </div>
            """,
            unsafe_allow_html=True
        )


# =================================================================
# PROFILE PAGE
# =================================================================
elif st.session_state.page == "profile":
    if require_auth():
        show_nav()
        
        st.markdown(
            """
            <div style="text-align: left; margin-bottom: 20px;">
                <h1 style="font-size: 2.5rem; font-weight: 800; color: #4C3A69; margin: 0;">
                    👤 Profile
                </h1>
                <p style="font-size: 1.05rem; color: #8E85A8; margin-top: 5px;">
                    Keep your academic background and professional interests updated to get accurate roadmap guidance.
                </p>
            </div>
            <hr style="border-color: #EAE6F3; margin-bottom: 25px;">
            """,
            unsafe_allow_html=True
        )

        existing_resp = api.get_profile(st.session_state.token)
        existing = {}
        if existing_resp.status_code == 200:
            resp_data = existing_resp.json()
            if resp_data.get("success") != False:
                existing = resp_data

        with st.form("profile_form"):
            education_level = st.selectbox(
                "Education level",
                ["High School", "Undergraduate", "Graduate", "Postgraduate", "Other"],
                index=0,
            )
            field_of_interest = st.text_input("Field of interest", value=existing.get("field_of_interest", ""))
            career_goal = st.text_input("Career goal", value=existing.get("career_goal", ""))
            skills = st.text_input(
                "Skills (comma separated)",
                value=", ".join(existing.get("skills", [])) if existing else "",
            )
            strengths = st.text_area("Strengths", value=existing.get("strengths", ""))
            weaknesses = st.text_area("Weaknesses", value=existing.get("weaknesses", ""))
            learning_style = st.selectbox(
                "Preferred learning style",
                ["Visual", "Reading/Writing", "Hands-on/Practical", "Auditory", "Mixed"],
            )
            time_commitment = st.number_input(
                "Time commitment (hours/week)", min_value=1, max_value=80, value=10
            )

            st.markdown("<br>", unsafe_allow_html=True)
            submitted = st.form_submit_button("Save profile")
            if submitted:
                payload = {
                    "education_level": education_level,
                    "field_of_interest": field_of_interest,
                    "career_goal": career_goal,
                    "skills": [s.strip() for s in skills.split(",") if s.strip()],
                    "strengths": strengths,
                    "weaknesses": weaknesses,
                    "preferred_learning_style": learning_style,
                    "time_commitment_hours_per_week": int(time_commitment),
                }
                resp = api.save_profile(st.session_state.token, payload)
                if resp.status_code == 200:
                    st.session_state.profile = resp.json()
                    st.success("Profile saved successfully!")
                else:
                    st.error(resp.json().get("detail", "Could not save profile."))
                    
        # Footer
        st.markdown(
            """
            <div class="footer">
                EDUMap © 2026 | AI-Powered Educational Guidance
            </div>
            """,
            unsafe_allow_html=True
        )


# =================================================================
# ROADMAP PAGE
# =================================================================
elif st.session_state.page == "roadmap":
    if require_auth():
        show_nav()
        
        st.markdown(
            """
            <div style="text-align: left; margin-bottom: 20px;">
                <h1 style="font-size: 2.5rem; font-weight: 800; color: #4C3A69; margin: 0;">
                    🗺️ Career Roadmap
                </h1>
                <p style="font-size: 1.05rem; color: #8E85A8; margin-top: 5px;">
                    Generate or view your personalized AI-driven educational milestones.
                </p>
            </div>
            <hr style="border-color: #EAE6F3; margin-bottom: 25px;">
            """,
            unsafe_allow_html=True
        )

        notes = st.text_area("Anything specific you'd like the roadmap to focus on? (optional)", placeholder="e.g. Include online courses, focus on deep learning frameworks...")
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="primary-btn">', unsafe_allow_html=True)
        generate_btn = st.button("Generate roadmap")
        st.markdown('</div>', unsafe_allow_html=True)
        
        if generate_btn:
            with st.spinner("Generating your personalized roadmap..."):
                resp = api.generate_roadmap(st.session_state.token, notes)
            if resp.status_code == 200:
                st.session_state.roadmap = resp.json()["content"]
                st.success("Roadmap generated!")
            else:
                st.error(resp.json().get("detail", "Could not generate roadmap."))

        if not st.session_state.roadmap:
            existing_resp = api.get_roadmap(st.session_state.token)
            if existing_resp.status_code == 200:
                resp_data = existing_resp.json()
                if resp_data.get("success") != False and "content" in resp_data:
                    st.session_state.roadmap = resp_data["content"]

        if st.session_state.roadmap:
            st.divider()
            with st.container(border=True):
                st.markdown(st.session_state.roadmap)
            
        # Footer
        st.markdown(
            """
            <div class="footer">
                EDUMap © 2026 | AI-Powered Educational Guidance
            </div>
            """,
            unsafe_allow_html=True
        )


# =================================================================
# DOCUMENTS PAGE
# =================================================================
elif st.session_state.page == "files":
    if require_auth():
        show_nav()
        
        st.markdown(
            """
            <div style="text-align: left; margin-bottom: 20px;">
                <h1 style="font-size: 2.5rem; font-weight: 800; color: #4C3A69; margin: 0;">
                    📁 Documents
                </h1>
                <p style="font-size: 1.05rem; color: #8E85A8; margin-top: 5px;">
                    Upload educational materials, curricula, or notes. The AI Assistant will reference them in your chat.
                </p>
            </div>
            <hr style="border-color: #EAE6F3; margin-bottom: 25px;">
            """,
            unsafe_allow_html=True
        )

        uploaded = st.file_uploader(
            "Upload a PDF, DOCX, TXT, CSV, or Excel file",
            type=["pdf", "docx", "txt", "csv", "xlsx", "xls"],
        )
        if uploaded:
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="primary-btn">', unsafe_allow_html=True)
            upload_btn = st.button("Upload")
            st.markdown('</div>', unsafe_allow_html=True)
            if upload_btn:
                with st.spinner("Processing document..."):
                    resp = api.upload_file(st.session_state.token, uploaded.name, uploaded.getvalue())
                if resp.status_code == 200:
                    st.success(f"Uploaded and processed: {resp.json()['filename']}")
                else:
                    st.error(resp.json().get("detail", "Upload failed."))

        st.divider()
        st.markdown("<h3 style='font-size: 1.6rem; font-weight: 700; color: #4C3A69;'>Your uploaded documents</h3>", unsafe_allow_html=True)
        
        files_resp = api.list_files(st.session_state.token)
        if files_resp.status_code == 200:
            files = files_resp.json()
            if files:
                doc_items = []
                for f in files:
                    doc_items.append(
                        f"""
                        <div class="document-item">
                            <span class="doc-icon">📄</span>
                            <div class="doc-info">
                                <span class="doc-name">{f['filename']}</span>
                                <span class="doc-date">Uploaded on {f['uploaded_at']}</span>
                            </div>
                        </div>
                        """
                    )
                doc_list_html = f'<div class="document-list">{"".join(doc_items)}</div>'
                st.markdown(doc_list_html, unsafe_allow_html=True)
            else:
                st.info("No documents uploaded yet.")
                
        # Footer
        st.markdown(
            """
            <div class="footer">
                EDUMap © 2026 | AI-Powered Educational Guidance
            </div>
            """,
            unsafe_allow_html=True
        )


# =================================================================
# CHATBOT PAGE
# =================================================================
elif st.session_state.page == "chatbot":
    if require_auth():
        show_nav()
        
        # Header
        st.markdown(
            """
            <div style="text-align: left; margin-bottom: 20px;">
                <h1 style="font-size: 2.5rem; font-weight: 800; color: #4C3A69; margin: 0;">
                    🌐 Career Assistant Chatbot
                </h1>
                <h4 style="font-size: 1.1rem; color: #8E85A8; margin-top: 10px; margin-bottom: 15px; font-weight: 400;">
                    Welcome to the <strong>EDUMap Career Assistant</strong>. Ask questions, seek resources, or query your uploaded documents.
                </h4>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Chat guidance container
        if not st.session_state.chat_messages:
            st.markdown(
                """
                <div class="chatbot-guidance">
                    <p>Ask questions about:</p>
                    <ul>
                        <li>🎓 Higher Education</li>
                        <li>💼 Career Opportunities</li>
                        <li>📚 Learning Resources</li>
                        <li>🏆 Scholarships</li>
                        <li>🎯 Skill Development</li>
                        <li>📝 Internship Guidance</li>
                    </ul>
                </div>
                """,
                unsafe_allow_html=True
            )

            # Load history if not loaded yet
            history_resp = api.get_chat_history(st.session_state.token)
            if history_resp.status_code == 200:
                st.session_state.chat_messages = history_resp.json()["messages"]

        # Display history message bubbles natively
        for msg in st.session_state.chat_messages:
            avatar = "👤" if msg["role"] == "user" else "🤖"
            with st.chat_message(msg["role"], avatar=avatar):
                st.markdown(msg["content"])

        user_query = st.chat_input("Ask a question to the chatbot:")
        if user_query:
            with st.chat_message("user", avatar="👤"):
                st.markdown(user_query)
            with st.spinner("Thinking..."):
                resp = api.send_chat_message(st.session_state.token, user_query)
            if resp.status_code == 200:
                st.session_state.chat_messages = resp.json()["messages"]
                st.rerun()
            else:
                st.error(resp.json().get("detail", "Chatbot request failed."))

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🧹 Clear conversation"):
            api.clear_chat_history(st.session_state.token)
            st.session_state.chat_messages = []
            st.rerun()
