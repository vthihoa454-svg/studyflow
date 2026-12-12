import hashlib
import json
from pathlib import Path

import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError


APP_DIR = Path(__file__).resolve().parent
APP_JS_URL = (
    "https://cdn.jsdelivr.net/gh/vthihoa454-svg/studyflow"
    "@1e584a47969cf97f40b97fb73ca07cb92340452f/static/app.js"
)

st.set_page_config(
    page_title="StudyFlow — Học tập có kế hoạch",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def build_html(
    user_namespace: str,
    display_name: str,
    user_email: str,
    google_client_id: str,
) -> str:
    html = (APP_DIR / "index.html").read_text(encoding="utf-8")
    css = (APP_DIR / "styles.css").read_text(encoding="utf-8")
    html = html.replace('<link rel="stylesheet" href="styles.css" />', "")
    html = html.replace('<script src="static/app.js" defer></script>', "")
    migration_script = f"""
    <script>
      function migrateStudyFlowStorage(oldKey, newKey) {{
        if (localStorage.getItem(newKey) !== null) return;
        const oldValue = localStorage.getItem(oldKey);
        if (oldValue === null) return;
        localStorage.setItem(newKey, oldValue);
        localStorage.removeItem(oldKey);
      }}
      migrateStudyFlowStorage(
        "studyflow-data-v1",
        "studyflow-data-v1:{user_namespace}"
      );
      migrateStudyFlowStorage(
        "studyflow-due-reminder-v1",
        "studyflow-due-reminder-v1:{user_namespace}"
      );
    </script>
    """
    display_name_json = json.dumps(display_name, ensure_ascii=True).replace("<", "\\u003c")
    user_email_json = json.dumps(user_email, ensure_ascii=True).replace("<", "\\u003c")
    client_id_json = json.dumps(google_client_id, ensure_ascii=True).replace("<", "\\u003c")
    namespace_json = json.dumps(user_namespace, ensure_ascii=True)
    storage_suffix_json = json.dumps(f":{user_namespace}", ensure_ascii=True)
    profile_script = (
        "<script>window.STUDYFLOW_AUTHENTICATED_NAME = "
        f"{display_name_json};</script>"
    )
    calendar_script = (
        "<script>"
        f"window.STUDYFLOW_AUTHENTICATED_EMAIL = {user_email_json};"
        f"window.STUDYFLOW_GOOGLE_CLIENT_ID = {client_id_json};"
        f"window.STUDYFLOW_USER_NAMESPACE = {namespace_json};"
        f"window.STUDYFLOW_STORAGE_SUFFIX = {storage_suffix_json};"
        "</script>"
    )
    app_script = f'<script src="{APP_JS_URL}"></script>'
    google_identity_script = '<script src="https://accounts.google.com/gsi/client" async></script>'
    html = html.replace(
        "</body>",
        f"{migration_script}{profile_script}{calendar_script}{app_script}{google_identity_script}\n</body>",
    )
    body_start = html.index("<body>") + len("<body>")
    body_end = html.rindex("</body>")
    return f"<style>{css}</style>{html[body_start:body_end]}"


def auth_is_configured() -> bool:
    try:
        auth = st.secrets["auth"]
    except (StreamlitSecretNotFoundError, KeyError):
        return False

    required_keys = (
        "redirect_uri",
        "cookie_secret",
        "client_id",
        "client_secret",
        "server_metadata_url",
    )
    return all(str(auth.get(key, "")).strip() for key in required_keys)


def render_privacy_policy() -> None:
    st.markdown(
        (APP_DIR / "privacy_policy.md").read_text(encoding="utf-8"),
        unsafe_allow_html=False,
    )
    st.markdown("[← Quay lại StudyFlow](https://studyflow-ylzkhxuubzwjxtcnmebzui.streamlit.app/)")


def render_terms_of_service() -> None:
    st.markdown(
        (APP_DIR / "terms_of_service.md").read_text(encoding="utf-8"),
        unsafe_allow_html=False,
    )
    st.markdown("[← Quay lại StudyFlow](https://studyflow-ylzkhxuubzwjxtcnmebzui.streamlit.app/)")


def render_login_page(configured: bool) -> None:
    st.markdown(
        """
        <style>
        @import url("https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap");
        .stApp {
            background:
                radial-gradient(ellipse at 12% 10%, #e8efff 0, transparent 34%),
                radial-gradient(ellipse at 88% 90%, #eaf8f4 0, transparent 30%),
                #f7f9fe;
        }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stMainBlockContainer"] {
            display: flex;
            min-height: 88vh;
            flex-direction: column;
            justify-content: center;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }
        .login-card {
            max-width: 430px;
            padding: 38px 36px 29px;
            margin: 0 auto;
            border: 1px solid #e9edf5;
            border-radius: 22px;
            background: #ffffff;
            box-shadow: 0 22px 65px #344c7914;
            text-align: center;
        }
        .login-brand {
            display: inline-flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 28px;
            color: #293752;
            font: 800 24px "Be Vietnam Pro", sans-serif;
            letter-spacing: -1px;
        }
        .login-mark {
            display: grid;
            width: 42px;
            height: 42px;
            place-items: center;
            border-radius: 14px;
            color: white;
            background: linear-gradient(140deg, #7d9dff, #5f81ec);
            box-shadow: 0 6px 14px #6586ef44;
            font-size: 23px;
        }
        .login-accent { color: #6484ed; }
        .login-card h1 {
            margin: 0;
            color: #293752;
            font: 800 25px "Be Vietnam Pro", sans-serif;
            letter-spacing: -.8px;
        }
        .login-card p {
            margin: 11px 0 0;
            color: #8995a8;
            font: 13px/1.7 "Be Vietnam Pro", sans-serif;
        }
        .login-note {
            margin-top: 19px;
            color: #a0aabb;
            font: 11px/1.6 "Be Vietnam Pro", sans-serif;
            text-align: center;
        }
        [data-testid="stButton"] > button {
            min-height: 46px;
            border: 0;
            border-radius: 10px;
            color: #fff;
            background: #6385ed;
            font-weight: 700;
            box-shadow: 0 6px 16px #6385ed30;
        }
        [data-testid="stButton"] > button:hover {
            border: 0;
            color: #fff;
            background: #5276e3;
        }
        @media (max-width: 560px) {
            .login-card { padding: 30px 21px 24px; }
            .login-card h1 { font-size: 22px; }
        }
        </style>
        <section class="login-card">
          <div class="login-brand">
            <span class="login-mark">↗</span>
            <span>Study<span class="login-accent">Flow</span></span>
          </div>
          <h1>Chào mừng bạn trở lại</h1>
          <p>Đăng nhập an toàn để tiếp tục quản lý công việc và kế hoạch học tập của bạn.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    if configured:
        left, center, right = st.columns([1, 2, 1])
        with center:
            st.button(
                "Tiếp tục với Google",
                key="studyflow-google-login",
                type="primary",
                use_container_width=True,
                on_click=st.login,
            )
        st.markdown(
            '<div class="login-note">Tài khoản được xác thực bởi Google. '
            "Mật khẩu không được lưu trong StudyFlow.</div>",
            unsafe_allow_html=True,
        )
    else:
        st.error(
            "Đăng nhập chưa được bật. Chủ sở hữu cần cấu hình Google OAuth "
            "trong Streamlit Secrets trước khi sử dụng."
        )
        st.caption(
            "Xem README.md để tạo OAuth client và thêm các khóa cấu hình. "
            "Không gửi client secret qua chat hoặc lưu vào GitHub."
        )


page = st.query_params.get("page")
if page == "privacy":
    render_privacy_policy()
    st.stop()
if page == "terms":
    render_terms_of_service()
    st.stop()

if not auth_is_configured():
    render_login_page(configured=False)
    st.stop()

if not st.user.is_logged_in:
    render_login_page(configured=True)
    st.stop()

user_id = st.user.get("sub") or st.user.get("email")
if not user_id:
    st.error("Nhà cung cấp đăng nhập không trả về mã tài khoản hợp lệ.")
    st.stop()

user_namespace = hashlib.sha256(str(user_id).encode("utf-8")).hexdigest()[:20]
user_email = str(st.user.get("email") or "").strip()
display_name = str(st.user.get("name") or "").strip()
if not display_name:
    display_name = str(st.user.get("given_name") or "").strip()
if not display_name:
    display_name = user_email.partition("@")[0] or "Bạn"
st.markdown(
    """
    <style>
    [data-testid="stHeader"] { display: none; }
    [data-testid="stMainBlockContainer"] { padding-top: 0 !important; }
    [data-testid="stMainBlockContainer"] [data-testid="stHorizontalBlock"] {
        width: calc(100% - 252px);
        margin-left: 252px;
        padding: 18px 42px 0;
        align-items: center;
    }
    @media (max-width: 1100px) and (min-width: 801px) {
        [data-testid="stMainBlockContainer"] [data-testid="stHorizontalBlock"] {
            width: calc(100% - 220px);
            margin-left: 220px;
            padding-right: 27px;
            padding-left: 27px;
        }
    }
    @media (max-width: 800px) {
        [data-testid="stMainBlockContainer"] [data-testid="stHorizontalBlock"] {
            width: 100%;
            margin-left: 0;
            padding: 14px 18px 0;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)
account, sign_out = st.columns([8, 1])
with account:
    st.caption(f"Đã đăng nhập{f' với {user_email}' if user_email else ''}")
with sign_out:
    st.button("Đăng xuất", on_click=st.logout, use_container_width=True)

st.html(
    build_html(user_namespace, display_name, user_email, str(st.secrets["auth"]["client_id"])),
    unsafe_allow_javascript=True,
)
