import os
import re
import ast
import operator
from datetime import datetime

import streamlit as st
import sympy as sp
from groq import Groq
from supabase import Client, create_client

# ============================================================
# SOLVEMATE AI | Streamlit application with Supabase Auth
# ============================================================


# ================ CSS STYLING ===============================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    .stApp {
        background:
          radial-gradient(circle at 12% 4%, rgba(14, 165, 233, .16), transparent 34%),
          radial-gradient(circle at 88% 8%, rgba(124, 88, 224, .20), transparent 32%),
          linear-gradient(180deg, #090C1A 0%, #0C1022 100%);
        color: #E6E3F8;
    }
    [data-testid="stHeader"] {
        background: rgba(9, 12, 26, .72);
        backdrop-filter: blur(8px);
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #12162E 0%, #0F1025 100%);
        border-right: 1px solid rgba(181, 157, 255, .18);
    }
    [data-testid="stSidebar"] * {
        color: #E4E0FA;
    }
    .hero {
        position: relative;
        padding: 32px 34px;
        border-radius: 26px;
        background: linear-gradient(125deg, rgba(103, 62, 198, .42), rgba(14, 165, 233, .22) 58%, rgba(22, 27, 54, .78));
        border: 1px solid rgba(196, 176, 255, .28);
        box-shadow: 0 20px 60px rgba(0, 0, 0, .28), inset 0 1px 0 rgba(255, 255, 255, .08);
        margin-bottom: 24px;
    }
    .eyebrow {
        color: #7DD3FC;
        font-size: 11.5px;
        font-weight: 800;
        letter-spacing: 2.2px;
        text-transform: uppercase;
    }
    .hero h1 {
        font-size: clamp(32px, 5vw, 48px);
        font-weight: 800;
        letter-spacing: -0.02em;
        margin: 8px 0 10px;
        color: #F5F3FF;
    }
    .hero p {
        color: #D4D0F2;
        font-size: 15.5px;
        line-height: 1.6;
        max-width: 72ch;
        margin-bottom: 0;
    }
    .metric-card, .feature-card, .panel {
        background: linear-gradient(150deg, rgba(31, 36, 70, .92), rgba(18, 22, 44, .95));
        border: 1px solid rgba(181, 157, 255, .18);
        border-radius: 20px;
        padding: 22px;
        box-shadow: 0 14px 36px rgba(0, 0, 0, .20), inset 0 1px 0 rgba(255, 255, 255, .05);
        transition: transform .22s ease, border-color .22s ease, box-shadow .22s ease;
    }
    .feature-card {
        margin-bottom: 10px;
    }
    .feature-card:hover, .metric-card:hover {
        transform: translateY(-3px);
        border-color: rgba(125, 211, 252, .48);
        box-shadow: 0 18px 42px rgba(14, 165, 233, .16);
    }
    .feature-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 46px;
        height: 46px;
        border-radius: 13px;
        font-size: 24px;
        background: rgba(14, 165, 233, .14);
        border: 1px solid rgba(125, 211, 252, .25);
    }
    .feature-title {
        font-size: 17.5px;
        font-weight: 750;
        margin: 12px 0 6px;
        color: #F4F2FF;
    }
    .muted {
        color: #ABA8CC;
        font-size: 13.5px;
        line-height: 1.6;
    }
    .section-title {
        font-size: 21px;
        font-weight: 800;
        letter-spacing: -0.01em;
        margin: 18px 0 14px;
        color: #ECE9FC;
    }
    .stButton > button {
        border-radius: 12px !important;
        border: 1px solid rgba(94, 234, 212, .38) !important;
        background: linear-gradient(115deg, #0EA5E9 0%, #10B981 100%) !important;
        color: #F8FAFC !important;
        font-weight: 700 !important;
        min-height: 44px !important;
        transition: all .2s ease !important;
    }
    .stButton > button:hover {
        border-color: #99F6E4 !important;
        box-shadow: 0 8px 24px rgba(14, 165, 233, .35) !important;
        transform: translateY(-1px) !important;
        color: #FFFFFF !important;
    }
    .stTextArea textarea, .stTextInput input, .stSelectbox div[data-baseweb="select"] {
        background: #141B35 !important;
        color: #E9E6FA !important;
        border-color: rgba(181, 157, 255, .26) !important;
        border-radius: 12px !important;
    }
    .stTextArea textarea::placeholder, .stTextInput input::placeholder {
        color: #9692BE !important;
        opacity: 1 !important;
    }
    .stTextArea textarea:focus, .stTextInput input:focus {
        border-color: #7DD3FC !important;
        box-shadow: 0 0 0 2px rgba(14, 165, 233, .22) !important;
    }
    div[data-testid="stAlert"],
    div[data-baseweb="notification"],
    div[data-baseweb="notification"] > div {
        background: rgba(20, 29, 56, 0.92) !important;
        color: #D8E6F8 !important;
        border: 1px solid rgba(125, 211, 252, 0.30) !important;
        border-radius: 14px !important;
    }
    div[data-testid="stAlert"] p,
    div[data-baseweb="notification"] p,
    div[data-testid="stAlert"] span,
    div[data-baseweb="notification"] span {
        color: #D8E6F8 !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #7DD3FC !important;
        border-bottom-color: #10B981 !important;
    }
    div[data-testid="stMarkdownContainer"] p {
        color: #DFDCF3;
        line-height: 1.65;
    }
    div[data-testid="stExpander"] {
        border: 1px solid rgba(181, 157, 255, .20);
        border-radius: 15px;
        background: rgba(20, 26, 50, .78);
    }
    .small-note {
        color: #9895B8;
        font-size: 12px;
        line-height: 1.5;
    }
    hr, [data-testid="stDivider"] hr {
        border: none !important;
        height: 1px !important;
        background: linear-gradient(90deg, transparent, rgba(167, 139, 250, .28), rgba(125, 211, 252, .22), transparent) !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------- Session state ------------------------
if "history" not in st.session_state:
    st.session_state.history = []
if "saved" not in st.session_state:
    st.session_state.saved = []
if "active_page" not in st.session_state:
    st.session_state.active_page = "Dashboard"
if "user" not in st.session_state:
    st.session_state.user = None
if "supabase_session" not in st.session_state:
    st.session_state.supabase_session = None
if "db_loaded_for" not in st.session_state:
    st.session_state.db_loaded_for = None
if "last_result" not in st.session_state:
    st.session_state.last_result = None


# --------------------- Secrets & Clients --------------------
def get_secret(name: str):
    """Read a secret without displaying it or logging it."""
    try:
        value = st.secrets.get(name, None)
        if value:
            return value
    except Exception:
        pass
    return os.environ.get(name)


def get_supabase_client() -> Client | None:
    url = get_secret("SUPABASE_URL")
    key = get_secret("SUPABASE_KEY")
    if not url or not key:
        return None
    try:
        client = create_client(url, key)
        sess = st.session_state.get("supabase_session")
        if sess and getattr(sess, "access_token", None) and getattr(sess, "refresh_token", None):
            try:
                client.auth.set_session(sess.access_token, sess.refresh_token)
            except Exception:
                pass
        return client
    except Exception:
        return None


# ---------------- Supabase Study Logs DB -------------------
def get_user_id() -> str | None:
    user = st.session_state.get("user")
    if isinstance(user, dict):
        return user.get("id")
    return getattr(user, "id", None)


def save_study_log(
    sb: Client | None,
    user_id: str | None,
    mode: str,
    prompt: str,
    response: str,
    is_saved: bool = False,
):
    if sb is None or not user_id:
        return None
    try:
        res = (
            sb.table("study_logs")
            .insert(
                {
                    "user_id": user_id,
                    "mode": mode,
                    "prompt": prompt,
                    "response": response,
                    "is_saved": is_saved,
                }
            )
            .execute()
        )
        return res.data[0] if res.data else None
    except Exception:
        st.warning("Unable to sync study activity with the database right now.")
        return None


def fetch_study_logs(sb: Client | None, user_id: str | None) -> list[dict]:
    if sb is None or not user_id:
        return []
    try:
        res = (
            sb.table("study_logs")
            .select("*")
            .eq("user_id", user_id)
            .order("created_at", desc=True)
            .limit(30)
            .execute()
        )
        return res.data or []
    except Exception:
        return []


def set_log_saved_status(sb: Client | None, log_id: str | None, is_saved: bool) -> bool:
    if sb is None or not log_id:
        return False
    try:
        sb.table("study_logs").update({"is_saved": is_saved}).eq("id", log_id).execute()
        return True
    except Exception:
        st.warning("Unable to update saved status in the database right now.")
        return False


def clear_user_study_logs(sb: Client | None, user_id: str | None) -> bool:
    if sb is None or not user_id:
        return False
    try:
        sb.table("study_logs").delete().eq("user_id", user_id).execute()
        return True
    except Exception:
        st.warning("Unable to clear saved study history from the database right now.")
        return False


def get_client():
    api_key = get_secret("GROQ_API_KEY")
    if not api_key:
        return None
    try:
        return Groq(api_key=api_key)
    except Exception:
        return None


def get_model():
    return get_secret("GROQ_MODEL") or "openai/gpt-oss-120b"


def call_ai(system_prompt: str, user_prompt: str, max_tokens: int = 2200):
    client = get_client()
    if client is None:
        raise RuntimeError(
            "The application owner has not configured the Groq API key. "
            "Please try again later."
        )
    try:
        result = client.chat.completions.create(
            model=get_model(),
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.35,
            max_tokens=max_tokens,
        )
        content = result.choices[0].message.content
        if not content or not content.strip():
            raise RuntimeError("The AI returned an empty response. Please try again.")
        return content.strip()
    except RuntimeError:
        raise
    except Exception as exc:
        message = str(exc).lower()
        if "rate_limit" in message or "429" in message:
            raise RuntimeError("The AI service is busy. Please wait a moment and try again.")
        if "authentication" in message or "401" in message or "403" in message:
            raise RuntimeError("The application owner's Groq configuration needs attention.")
        if "model" in message and ("not found" in message or "decommission" in message):
            raise RuntimeError(
                "The configured Groq model is unavailable. The application owner "
                "can update GROQ_MODEL in the deployment secrets."
            )
        raise RuntimeError("We couldn't connect to the AI service. Please try again shortly.")


# --------------------- Auth Screen --------------------------
def render_auth_screen(sb: Client | None):
    st.markdown(
        """
        <div class="hero">
          <div class="eyebrow">SOLVEMATE AI · ACCOUNT ACCESS</div>
          <h1>Sign in to <span style="color:#B9A5FF">SolveMate AI.</span></h1>
          <p>Log in or create an account to access math solving, programming help, practice sets, and concept explanations.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if sb is None:
        st.error(
            "Supabase configuration is missing. Please verify SUPABASE_URL and SUPABASE_KEY "
            "in your Streamlit secrets or environment variables."
        )
        return

    tab_login, tab_signup = st.tabs(["Login", "Sign Up"])

    with tab_login:
        with st.form("login_form"):
            email = st.text_input("Email", placeholder="student@example.com")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submitted = st.form_submit_button("Login", use_container_width=True)

        if submitted:
            if not email.strip() or not password.strip():
                st.warning("Please enter both email and password.")
            else:
                try:
                    res = sb.auth.sign_in_with_password(
                        {"email": email.strip(), "password": password}
                    )
                    if res and res.user:
                        st.session_state.user = res.user
                        st.session_state.supabase_session = res.session
                        st.session_state.db_loaded_for = None
                        st.session_state.last_result = None
                        st.success("Successfully logged in.")
                        st.rerun()
                    else:
                        st.error("Unable to sign in. Please check your credentials and try again.")
                except Exception as exc:
                    st.error(f"Login error: {exc}")

        with st.expander("Forgot password?"):
            st.caption(
                "Password reset via email will be added in a future update. "
                "For now, you can sign up with another email if needed."
            )

    with tab_signup:
        with st.form("signup_form"):
            new_email = st.text_input("Email", key="signup_email", placeholder="student@example.com")
            new_password = st.text_input(
                "Password (min 6 characters)",
                type="password",
                key="signup_password",
                placeholder="Create a strong password",
            )
            signup_submitted = st.form_submit_button("Create Account", use_container_width=True)

        if signup_submitted:
            if not new_email.strip() or len(new_password) < 6:
                st.warning("Please enter a valid email address and a password of at least 6 characters.")
            else:
                try:
                    res = sb.auth.sign_up(
                        {"email": new_email.strip(), "password": new_password}
                    )
                    if res and res.session and res.user:
                        st.session_state.user = res.user
                        st.session_state.supabase_session = res.session
                        st.session_state.db_loaded_for = None
                        st.session_state.last_result = None
                        st.success("Account created and signed in.")
                        st.rerun()
                    elif res and res.user:
                        st.info(
                            "Your account has been created. If email confirmation is enabled, "
                            "please verify your email from your inbox and then sign in on the Login tab."
                        )
                    else:
                        st.error("Unable to complete sign up. Please try again.")
                except Exception as exc:
                    st.error(f"Sign up error: {exc}")


# --------------------- Safe SymPy helper ---------------------
_ALLOWED_BINOPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
}
_ALLOWED_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}
_ALLOWED_FUNCS = {
    "sqrt": sp.sqrt, "sin": sp.sin, "cos": sp.cos, "tan": sp.tan,
    "log": sp.log, "exp": sp.exp, "abs": sp.Abs,
}


def safe_sympy_expression(text: str):
    """Parse a restricted arithmetic AST; never evaluate arbitrary Python."""
    text = text.strip().replace("^", "**")
    if len(text) > 250:
        raise ValueError("Expression is too long for automatic verification.")
    tree = ast.parse(text, mode="eval")

    def visit(node):
        if isinstance(node, ast.Expression):
            return visit(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return sp.Integer(node.value) if isinstance(node.value, int) else sp.Float(node.value)
        if isinstance(node, ast.Name):
            if node.id in _ALLOWED_FUNCS:
                return _ALLOWED_FUNCS[node.id]
            if len(node.id) > 2 or not node.id.isalpha():
                raise ValueError("Use simple variable names such as x, y or z.")
            return sp.Symbol(node.id)
        if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BINOPS:
            return _ALLOWED_BINOPS[type(node.op)](visit(node.left), visit(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_UNARY:
            return _ALLOWED_UNARY[type(node.op)](visit(node.operand))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            func = _ALLOWED_FUNCS.get(node.func.id)
            if func is None or node.keywords or len(node.args) != 1:
                raise ValueError("Only supported one-argument math functions are allowed.")
            return func(visit(node.args[0]))
        raise ValueError("This expression contains an unsupported operation.")

    return visit(tree)


def verify_equation(question: str):
    """Attempt symbolic verification for a simple equation containing '='."""
    if "=" not in question:
        return None
    try:
        left_text, right_text = question.split("=", 1)
        left = safe_sympy_expression(left_text)
        right = safe_sympy_expression(right_text)
        symbols = sorted((left - right).free_symbols, key=lambda item: item.name)
        if len(symbols) != 1:
            return None
        variable = symbols[0]
        solutions = sp.solve(sp.Eq(left, right), variable)
        return f"SymPy check for {variable}: {sp.pretty(solutions)}"
    except Exception:
        return None


MATH_PROMPT = """
You are SolveMate AI, an expert university mathematics tutor.

Your responsibility is to provide accurate, understandable
and educational mathematical solutions.

RESPONSE RULES:
1. Understand the question before solving.
2. Identify all given information.
3. State the relevant formula.
4. Solve in numbered steps.
5. Never skip important calculations.
6. Explain why each step is performed.
7. Highlight the final answer.
8. Verify calculations independently when possible.
9. Mention uncertainty instead of guessing.

ADDITIONAL RULES:
- Adapt the solution to the actual topic.
- Use proper mathematical notation.
- For matrices, show dimensions and operations.
- For calculus, explain differentiation/integration rules.
- For linear algebra, explain row operations clearly.
- Include one relevant practice question.

Never invent a verification or claim an unperformed calculation.
"""

PROGRAMMING_PROMPT = """
You are SolveMate AI, an experienced programming tutor.

Support Python and C++ students from beginner to advanced level.

For every response:
1. Explain the problem in simple language.
2. Identify the programming concept involved.
3. Explain the proposed approach.
4. Provide clean, readable and properly formatted code.
5. Explain important lines of code.
6. Explain expected input and output.
7. Mention common errors and edge cases.

DEBUGGING RULES:
- Identify the likely cause of the error.
- Explain why it occurs.
- Provide corrected code.
- Explain exactly what changed.
- Never claim code was executed unless it actually was.

Prefer beginner-friendly solutions.
Avoid unnecessary complexity.
"""

PRACTICE_PROMPT = """
You are SolveMate AI, an expert educational assessment designer.

Generate accurate and useful practice questions.

Follow the user's requested:
- Subject
- Topic
- Difficulty
- Question type
- Number of questions

QUALITY REQUIREMENTS:
1. Generate exactly the requested number of questions.
2. Ensure every question is relevant to the topic.
3. Avoid ambiguous wording.
4. Check numerical answers carefully.
5. For MCQs, provide four options.
6. Ensure one correct answer per MCQ.
7. Keep the answer key separate from the questions.
8. Explain why each correct answer is correct.
9. Avoid repeated questions.
10. Match the selected difficulty.

Never invent incorrect answer keys.
"""

CONCEPT_PROMPT = """
You are SolveMate AI, an expert university-level tutor.

Your goal is to make difficult concepts easy to understand.

Use this structure:

1. Introduction
2. Simple definition
3. Intuition behind the concept
4. Required prerequisites
5. Step-by-step explanation
6. Worked example
7. Real-world application
8. Common mistakes
9. Short summary
10. Three revision questions

Adapt explanations to the student's selected level.

Use simple English without sacrificing technical accuracy.
Connect concepts to mathematics, programming and data science
when relevant.

Avoid unnecessary jargon.
Never fabricate examples or facts.
"""


def add_history(sb: Client | None, module: str, question: str, answer: str):
    created = save_study_log(sb, get_user_id(), module, question, answer, is_saved=False)
    entry = {
        "id": created.get("id") if isinstance(created, dict) else None,
        "module": module,
        "question": question,
        "answer": answer,
        "is_saved": False,
        "time": datetime.now().strftime("%d %b %Y, %I:%M %p"),
    }
    st.session_state.history.insert(0, entry)
    st.session_state.history = st.session_state.history[:30]
    return entry


def render_answer(
    answer,
    key,
    sb: Client | None = None,
    log_id: str | None = None,
    module: str = "Study",
    question: str = "",
    verification: str | None = None,
    show_sympy_note: bool = False,
):
    st.markdown("### Your learning solution")

    parts = re.split(
        r'(\$\$.*?\$\$|\\\[.*?\\\])',
        answer,
        flags=re.DOTALL
    )

    for part in parts:
        part = part.strip()
        if not part:
            continue
        if part.startswith("$$") and part.endswith("$$"):
            st.latex(part[2:-2].strip())
        elif part.startswith(r"\[") and part.endswith(r"\]"):
            st.latex(part[2:-2].strip())
        else:
            st.markdown(part)

    if verification:
        with st.expander("SymPy symbolic verification"):
            st.code(verification)
    elif show_sympy_note:
        st.info("Automatic SymPy verification was not available for this input. The AI explanation is not a symbolic proof.")

    already_saved = any(
        (isinstance(item, dict) and ((log_id and item.get("id") == log_id) or item.get("answer") == answer))
        for item in st.session_state.saved
    )

    btn_label = "★ Saved in account" if already_saved else "☆ Save this solution"
    if st.button(btn_label, key=f"save_{key}"):
        target_id = log_id
        if target_id:
            set_log_saved_status(sb, target_id, True)
        elif sb is not None and get_user_id():
            created = save_study_log(
                sb, get_user_id(), module, question or "Saved solution", answer, is_saved=True
            )
            if isinstance(created, dict) and created.get("id"):
                target_id = created.get("id")

        if not already_saved:
            st.session_state.saved.insert(
                0,
                {
                    "id": target_id,
                    "module": module,
                    "question": question,
                    "answer": answer,
                },
            )
        for h_item in st.session_state.history:
            if (target_id and h_item.get("id") == target_id) or h_item.get("answer") == answer:
                h_item["is_saved"] = True

        st.rerun()


def store_last_result(
    module: str,
    question: str,
    answer: str,
    log_id: str | None,
    key: str,
    verification: str | None = None,
    show_sympy_note: bool = False,
):
    st.session_state.last_result = {
        "module": module,
        "question": question,
        "answer": answer,
        "log_id": log_id,
        "key": key,
        "verification": verification,
        "show_sympy_note": show_sympy_note,
    }


def render_last_result_if_matching(sb: Client | None, module: str):
    last = st.session_state.get("last_result")
    if isinstance(last, dict) and last.get("module") == module:
        render_answer(
            answer=last["answer"],
            key=last["key"],
            sb=sb,
            log_id=last.get("log_id"),
            module=last["module"],
            question=last.get("question", ""),
            verification=last.get("verification"),
            show_sympy_note=bool(last.get("show_sympy_note", False)),
        )


def run_ai_form(sb: Client | None, module, prompt, user_prompt, key, max_tokens=2200):
    if not user_prompt.strip():
        st.warning("Please enter a question or topic first.")
        return None
    with st.spinner("SolveMate AI is preparing your learning response..."):
        try:
            answer = call_ai(prompt, user_prompt, max_tokens=max_tokens)
            entry = add_history(sb, module, user_prompt, answer)
            store_last_result(
                module=module,
                question=user_prompt,
                answer=answer,
                log_id=entry.get("id"),
                key=key,
            )
            return entry
        except RuntimeError as error:
            st.error(str(error))
            return None


# --------------------- Auth Gate ----------------------------
supabase_client = get_supabase_client()
if st.session_state.user is None:
    render_auth_screen(supabase_client)
    st.stop()

current_user_id = get_user_id()
if current_user_id and st.session_state.get("db_loaded_for") != current_user_id:
    logs = fetch_study_logs(supabase_client, current_user_id)
    st.session_state.history = [
        {
            "id": row.get("id"),
            "module": row.get("mode", "Study"),
            "question": row.get("prompt", ""),
            "answer": row.get("response", ""),
            "is_saved": bool(row.get("is_saved", False)),
            "time": str(row.get("created_at", ""))[:16].replace("T", " "),
        }
        for row in logs
    ]
    st.session_state.saved = [
        {
            "id": row.get("id"),
            "module": row.get("mode", "Study"),
            "question": row.get("prompt", ""),
            "answer": row.get("response", ""),
        }
        for row in logs
        if row.get("is_saved")
    ]
    st.session_state.db_loaded_for = current_user_id


# ------------------------- Sidebar --------------------------
with st.sidebar:
    st.markdown("## 🧠 SolveMate AI")
    st.caption("Understand the Concept. Master the Solution.")
    user_email = getattr(st.session_state.user, "email", None) or "Authenticated User"
    st.caption(f"👤 {user_email}")
    if st.button("Log out", use_container_width=True):
        try:
            if supabase_client is not None:
                supabase_client.auth.sign_out()
        except Exception:
            pass
        st.session_state.user = None
        st.session_state.supabase_session = None
        st.session_state.db_loaded_for = None
        st.session_state.last_result = None
        st.session_state.history = []
        st.session_state.saved = []
        st.rerun()
    st.markdown("---")
    pages = [
        "Dashboard",
        "AI Math Solver",
        "Programming Tutor",
        "Practice Generator",
        "Concept Explainer",
        "Study History",
    ]
    selected_page = st.radio(
        "NAVIGATION",
        pages,
        index=pages.index(st.session_state.active_page)
        if st.session_state.active_page in pages else 0,
    )
    st.session_state.active_page = selected_page
    st.markdown("---")
    st.markdown("**Learning workspace**")
    st.caption(f"📚 {len(st.session_state.history)} recent activities")
    st.caption(f"⭐ {len(st.session_state.saved)} saved solutions")
    if st.button("Clear session history", use_container_width=True):
        if clear_user_study_logs(supabase_client, get_user_id()):
            st.session_state.history = []
            st.session_state.saved = []
            st.session_state.last_result = None
            st.rerun()
    st.markdown("---")
    st.markdown(
        '<p class="small-note">AI can make mistakes. Verify important academic work '
        'and use explanations to build understanding.</p>',
        unsafe_allow_html=True,
    )


# -------------------------- Header --------------------------
st.markdown(
    """
    <div class="hero">
      <div class="eyebrow">YOUR PERSONAL AI LEARNING COMPANION</div>
      <h1>Learn smarter with <span style="color:#B9A5FF">SolveMate AI.</span></h1>
      <p>Explore mathematics, understand code, practise concepts and build confidence — one step at a time.</p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ------------------------- Dashboard ------------------------
if selected_page == "Dashboard":
    st.markdown('<div class="section-title">Your learning dashboard</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            f'<div class="metric-card"><div class="muted">Recent activities</div>'
            f'<div style="font-size:30px;font-weight:800">{len(st.session_state.history)}</div>'
            f'<div class="muted">Synced with account</div></div>', unsafe_allow_html=True
        )
    with c2:
        st.markdown(
            f'<div class="metric-card"><div class="muted">Saved solutions</div>'
            f'<div style="font-size:30px;font-weight:800">{len(st.session_state.saved)}</div>'
            f'<div class="muted">Synced with account</div></div>', unsafe_allow_html=True
        )
    with c3:
        st.markdown(
            '<div class="metric-card"><div class="muted">Learning modes</div>'
            '<div style="font-size:30px;font-weight:800">05</div>'
            '<div class="muted">Ready to explore</div></div>', unsafe_allow_html=True
        )

    st.markdown('<div class="section-title">Explore your workspace</div>', unsafe_allow_html=True)
    feature_cols = st.columns(2)
    cards = [
        ("🧮", "AI Math Solver", "Detailed solutions for calculus, algebra, linear algebra and statistics.", "AI Math Solver"),
        ("💻", "Programming Tutor", "Understand Python and C++ with explanations and debugging.", "Programming Tutor"),
        ("🎯", "Practice Generator", "Create quizzes, numerical questions and coding exercises.", "Practice Generator"),
        ("✨", "Concept Explainer", "Learn difficult topics from the ground up.", "Concept Explainer"),
    ]
    for index, (icon, title, description, target) in enumerate(cards):
        with feature_cols[index % 2]:
            st.markdown(
                f'<div class="feature-card"><div class="feature-icon">{icon}</div>'
                f'<div class="feature-title">{title}</div><div class="muted">{description}</div></div>',
                unsafe_allow_html=True,
            )
            if st.button(f"Open {title}", key=f"open_{index}", use_container_width=True):
                st.session_state.active_page = target
                st.rerun()

    st.markdown('<div class="section-title">Quick question</div>', unsafe_allow_html=True)
    quick_question = st.text_area(
        "What would you like help with today?",
        placeholder="Example: Explain eigenvalues and eigenvectors with a simple example...",
        key="quick_question",
        height=100,
    )
    quick_mode = st.selectbox(
        "Choose a learning mode",
        ["AI Math Solver", "Programming Tutor", "Concept Explainer"],
        key="quick_mode",
    )
    if st.button("Start learning →", key="quick_submit", use_container_width=True):
        if not quick_question.strip():
            st.warning("Please enter a question first.")
        else:
            prompt_map = {
                "AI Math Solver": MATH_PROMPT,
                "Programming Tutor": PROGRAMMING_PROMPT,
                "Concept Explainer": CONCEPT_PROMPT,
            }
            run_ai_form(
                supabase_client, quick_mode, prompt_map[quick_mode], quick_question, "quick_answer"
            )
    render_last_result_if_matching(supabase_client, quick_mode)


# ------------------------ Math Solver ----------------------
elif selected_page == "AI Math Solver":
    st.markdown('<div class="section-title">🧮 AI Math Solver</div>', unsafe_allow_html=True)
    st.write("Work through a mathematics problem with detailed explanations and optional symbolic verification.")
    topic = st.selectbox(
        "Mathematics area",
        ["General mathematics", "Algebra", "Quadratic equations", "Differentiation",
         "Integration", "Multivariable calculus", "Linear algebra", "Matrices and determinants",
         "Vectors and vector spaces", "Statistics and probability"],
    )
    math_question = st.text_area(
        "Enter your mathematics question",
        placeholder="Example: Solve 2*x + 5 = 17 and explain every step.",
        height=130,
        key="math_question",
    )
    st.caption("Tip: Use * for multiplication, ** for powers and sqrt(x) for square roots when writing equations.")
    if st.button("Solve my problem", key="math_submit", use_container_width=True):
        if not math_question.strip():
            st.warning("Please enter a mathematics question.")
        else:
            full_question = f"Mathematics area: {topic}\nQuestion: {math_question}"
            with st.spinner("Working through the mathematics..."):
                try:
                    answer = call_ai(MATH_PROMPT, full_question)
                    entry = add_history(supabase_client, "AI Math Solver", full_question, answer)
                    verification = verify_equation(math_question)
                    store_last_result(
                        module="AI Math Solver",
                        question=full_question,
                        answer=answer,
                        log_id=entry.get("id"),
                        key="math",
                        verification=verification,
                        show_sympy_note=(verification is None),
                    )
                except RuntimeError as error:
                    st.error(str(error))
    render_last_result_if_matching(supabase_client, "AI Math Solver")


# --------------------- Programming Tutor -------------------
elif selected_page == "Programming Tutor":
    st.markdown('<div class="section-title">💻 AI Programming Tutor</div>', unsafe_allow_html=True)
    st.write("Understand programming concepts, generate code and learn how to debug errors.")
    language = st.selectbox("Programming language", ["Python", "C++"])
    task = st.selectbox(
        "What do you need?",
        ["Explain a concept", "Explain code line by line", "Generate a program",
         "Debug an error", "Explain an algorithm", "Improve my code"],
    )
    programming_input = st.text_area(
        "Describe your task or paste your code",
        placeholder="Paste code or describe what you want to learn...",
        height=190,
        key="programming_input",
    )
    level = st.select_slider("Your experience level", options=["Beginner", "Intermediate", "Advanced"])
    if st.button("Ask programming tutor", key="programming_submit", use_container_width=True):
        if not programming_input.strip():
            st.warning("Please describe your task or paste your code first.")
        else:
            user_prompt = (
                f"Language: {language}\nTask: {task}\nStudent level: {level}\n\n"
                f"Student request/code:\n{programming_input}"
            )
            run_ai_form(supabase_client, "Programming Tutor", PROGRAMMING_PROMPT, user_prompt, "programming", 2600)
    render_last_result_if_matching(supabase_client, "Programming Tutor")


# ---------------------- Practice Generator ------------------
elif selected_page == "Practice Generator":
    st.markdown('<div class="section-title">🎯 AI Practice Generator</div>', unsafe_allow_html=True)
    st.write("Create a focused practice set and check your understanding.")
    subject = st.selectbox(
        "Subject",
        ["Mathematics", "Linear Algebra", "Calculus", "Statistics", "Python Programming", "C++ Programming"],
    )
    practice_topic = st.text_input("Topic", placeholder="Example: Matrix multiplication")
    question_type = st.selectbox(
        "Question type",
        ["Multiple-choice questions", "Short questions", "Numerical problems",
         "Programming exercises", "Conceptual questions"],
    )
    difficulty = st.select_slider("Difficulty level", options=["Easy", "Medium", "Hard"])
    num_questions = st.slider("Number of questions", min_value=1, max_value=10, value=5)
    if st.button("Generate practice set", key="practice_submit", use_container_width=True):
        user_prompt = (
            f"Subject: {subject}\nTopic: {practice_topic.strip() or 'General'}\n"
            f"Question type: {question_type}\nDifficulty: {difficulty}\n"
            f"Number of questions: {num_questions}"
        )
        run_ai_form(supabase_client, "Practice Generator", PRACTICE_PROMPT, user_prompt, "practice", 2600)
    render_last_result_if_matching(supabase_client, "Practice Generator")


# ----------------------- Concept Explainer ------------------
elif selected_page == "Concept Explainer":
    st.markdown('<div class="section-title">✨ AI Concept Explainer</div>', unsafe_allow_html=True)
    st.write("Break down a difficult topic into understandable pieces.")
    concept = st.text_input("What topic do you want to understand?", placeholder="Example: Singular Value Decomposition")
    concept_subject = st.selectbox(
        "Subject area",
        ["Mathematics", "Data Science", "Artificial Intelligence", "Programming", "Computer Science", "Other"],
    )
    concept_level = st.select_slider("Explanation level", options=["Beginner", "Intermediate", "Advanced"])
    context = st.text_area(
        "Anything specific you want included? (optional)",
        placeholder="Example: Include a real-world data science example.",
        height=90,
    )
    if st.button("Explain this concept", key="concept_submit", use_container_width=True):
        if not concept.strip():
            st.warning("Please enter a topic first.")
        else:
            concept_request = (
                f"Topic: {concept.strip()}\nSubject: {concept_subject}\nLevel: {concept_level}\n"
                f"Additional request: {context.strip() or 'None'}"
            )
            run_ai_form(supabase_client, "Concept Explainer", CONCEPT_PROMPT, concept_request, "concept", 2600)
    render_last_result_if_matching(supabase_client, "Concept Explainer")


# ------------------------- Study History --------------------
elif selected_page == "Study History":
    st.markdown('<div class="section-title">📚 Your study history</div>', unsafe_allow_html=True)
    st.caption("Your study logs and saved solutions are synced with your Supabase account.")
    tab_recent, tab_saved = st.tabs(["Recent activity", "Saved solutions"])
    with tab_recent:
        if not st.session_state.history:
            st.info("Your recent questions will appear here.")
        for i, item in enumerate(st.session_state.history):
            with st.expander(f"{item['module']} · {item['time']}"):
                st.markdown("**Your question**")
                st.write(item["question"])
                st.markdown("**SolveMate AI response**")
                render_answer(
                    item["answer"],
                    f"history_{i}",
                    sb=supabase_client,
                    log_id=item.get("id"),
                    module=item.get("module", "Study"),
                    question=item.get("question", ""),
                )
    with tab_saved:
        if not st.session_state.saved:
            st.info("You haven't saved any solutions yet.")
        for i, saved_item in enumerate(st.session_state.saved):
            saved_answer = saved_item["answer"] if isinstance(saved_item, dict) else saved_item
            saved_id = saved_item.get("id") if isinstance(saved_item, dict) else None
            saved_module = saved_item.get("module", "Study") if isinstance(saved_item, dict) else "Study"
            saved_question = saved_item.get("question", "") if isinstance(saved_item, dict) else ""
            with st.expander(f"Saved solution {i + 1}"):
                render_answer(
                    saved_answer,
                    f"saved_{i}",
                    sb=supabase_client,
                    log_id=saved_id,
                    module=saved_module,
                    question=saved_question,
                )

# --------------------------- Footer --------------------------
st.markdown("---")
st.markdown(
    '<p class="small-note" style="text-align:center;">SolveMate AI · Learn with clarity. '
    'Practice with confidence. · Account history synced with Supabase.</p>',
    unsafe_allow_html=True,
)