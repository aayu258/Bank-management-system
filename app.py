import json
import random
import string
from pathlib import Path

import streamlit as st


# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="NovaBank | Management System",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# CUSTOM CSS
# =========================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    * {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 10% 10%, rgba(99,102,241,.16), transparent 30%),
            radial-gradient(circle at 90% 20%, rgba(14,165,233,.13), transparent 28%),
            linear-gradient(135deg, #f8fafc 0%, #eef2ff 48%, #f8fafc 100%);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f172a 0%, #172554 100%);
    }

    [data-testid="stSidebar"] * {
        color: #f8fafc !important;
    }

    .hero {
        padding: 28px 32px;
        border-radius: 24px;
        background: linear-gradient(135deg, #111827 0%, #312e81 55%, #0369a1 100%);
        color: white;
        box-shadow: 0 18px 50px rgba(15,23,42,.20);
        margin-bottom: 24px;
    }

    .hero h1 {
        margin: 0;
        font-size: 38px;
        font-weight: 800;
        letter-spacing: -1px;
    }

    .hero p {
        margin: 8px 0 0;
        color: #dbeafe;
        font-size: 15px;
    }

    .card {
        background: rgba(255,255,255,.88);
        border: 1px solid rgba(148,163,184,.20);
        border-radius: 20px;
        padding: 22px;
        box-shadow: 0 10px 35px rgba(15,23,42,.08);
        margin-bottom: 18px;
    }

    .metric {
        background: rgba(255,255,255,.92);
        border-radius: 18px;
        padding: 18px 20px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 8px 25px rgba(15,23,42,.06);
    }

    .metric-label {
        color: #64748b;
        font-size: 13px;
        font-weight: 600;
    }

    .metric-value {
        color: #0f172a;
        font-size: 28px;
        font-weight: 800;
        margin-top: 5px;
    }

    .account-box {
        padding: 20px;
        border-radius: 18px;
        background: linear-gradient(135deg, #eef2ff, #e0f2fe);
        border: 1px solid #c7d2fe;
        margin: 10px 0 18px;
    }

    .success-box {
        padding: 16px;
        border-radius: 14px;
        background: #ecfdf5;
        border: 1px solid #a7f3d0;
        color: #065f46;
        font-weight: 600;
    }

    .danger-box {
        padding: 16px;
        border-radius: 14px;
        background: #fef2f2;
        border: 1px solid #fecaca;
        color: #991b1b;
        font-weight: 600;
    }

    .stButton > button {
        border-radius: 12px;
        font-weight: 700;
        border: 0;
        min-height: 44px;
    }

    div[data-testid="stForm"] {
        background: rgba(255,255,255,.82);
        border: 1px solid #e2e8f0;
        padding: 22px;
        border-radius: 20px;
        box-shadow: 0 8px 30px rgba(15,23,42,.06);
    }

    footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)


# =========================================================
# BANK CLASS
# =========================================================
class Bank:
    database = "database.json"
    data = []

    if Path(database).exists():
        try:
            with open(database, "r", encoding="utf-8") as fs:
                data = json.load(fs)
        except (json.JSONDecodeError, OSError):
            data = []

    @classmethod
    def update(cls):
        with open(cls.database, "w", encoding="utf-8") as fs:
            json.dump(cls.data, fs, indent=4)

    @classmethod
    def account_generate(cls):
        alpha = random.choices(string.ascii_letters, k=8)
        num = random.choices(string.digits, k=4)
        acc = alpha + num
        random.shuffle(acc)
        return "".join(acc)

    @classmethod
    def find_user(cls, accno, pin):
        return next(
            (
                user for user in cls.data
                if user["AccountNo."] == accno and user["pin"] == pin
            ),
            None,
        )


# =========================================================
# HEADER
# =========================================================
st.markdown("""
<div class="hero">
    <h1>🏦 NovaBank</h1>
    <p>Modern Bank Management System • Secure • Simple • Beautiful</p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================
st.sidebar.markdown("## 🏦 NovaBank")
st.sidebar.caption("Bank Management Dashboard")
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "Navigation",
    [
        "📊 Dashboard",
        "➕ Create Account",
        "💰 Deposit Money",
        "💸 Withdraw Money",
        "👤 Account Details",
        "✏️ Update Details",
        "🗑️ Delete Account",
    ],
)

st.sidebar.markdown("---")
st.sidebar.caption("Built with Python + Streamlit")


# =========================================================
# DASHBOARD
# =========================================================
if menu == "📊 Dashboard":
    total_accounts = len(Bank.data)
    total_balance = sum(user["balance"] for user in Bank.data)
    average_balance = (
        total_balance / total_accounts if total_accounts else 0
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            f'<div class="metric"><div class="metric-label">TOTAL ACCOUNTS</div>'
            f'<div class="metric-value">{total_accounts}</div></div>',
            unsafe_allow_html=True,
        )

    with c2:
        st.markdown(
            f'<div class="metric"><div class="metric-label">TOTAL BALANCE</div>'
            f'<div class="metric-value">₹{total_balance:,.0f}</div></div>',
            unsafe_allow_html=True,
        )

    with c3:
        st.markdown(
            f'<div class="metric"><div class="metric-label">AVERAGE BALANCE</div>'
            f'<div class="metric-value">₹{average_balance:,.0f}</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("### 📌 Quick Overview")

    if Bank.data:
        rows = []
        for user in Bank.data:
            rows.append(
                {
                    "Name": user["name"],
                    "Age": user["age"],
                    "Email": user["email"],
                    "Account Number": user["AccountNo."],
                    "Balance": f'₹{user["balance"]:,.2f}',
                }
            )
        st.dataframe(rows, use_container_width=True, hide_index=True)
    else:
        st.info("No accounts found. Create your first account from the sidebar.")


# =========================================================
# CREATE ACCOUNT
# =========================================================
elif menu == "➕ Create Account":
    st.header("➕ Create New Account")
    st.write("Fill in the details below to create a new bank account.")

    with st.form("create_account"):
        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("Full Name")
            age = st.number_input("Age", min_value=1, max_value=120, value=18)
            email = st.text_input("Email Address")

        with col2:
            pin = st.text_input("4-Digit PIN", type="password", max_chars=4)

        submitted = st.form_submit_button(
            "🚀 Create Account",
            use_container_width=True,
        )

    if submitted:
        if not name.strip():
            st.error("Please enter your name.")
        elif age < 12:
            st.error("Account can be created only for age 12 or above.")
        elif not email.strip() or "@" not in email:
            st.error("Please enter a valid email.")
        elif not pin.isdigit() or len(pin) != 4:
            st.error("PIN must contain exactly 4 digits.")
        else:
            account_no = Bank.account_generate()

            info = {
                "name": name.strip(),
                "age": int(age),
                "email": email.strip(),
                "AccountNo.": account_no,
                "pin": int(pin),
                "balance": 0,
            }

            Bank.data.append(info)
            Bank.update()

            st.success("Account created successfully!")
            st.markdown(
                f"""
                <div class="account-box">
                    <b>🎉 Your account is ready!</b><br><br>
                    <b>Account Number:</b> {account_no}<br>
                    <b>Opening Balance:</b> ₹0
                </div>
                """,
                unsafe_allow_html=True,
            )


# =========================================================
# DEPOSIT
# =========================================================
elif menu == "💰 Deposit Money":
    st.header("💰 Deposit Money")

    with st.form("deposit_form"):
        accno = st.text_input("Account Number")
        pin = st.text_input("PIN", type="password", max_chars=4)
        amount = st.number_input("Deposit Amount (₹)", min_value=1.0, step=100.0)

        submitted = st.form_submit_button(
            "💰 Deposit",
            use_container_width=True,
        )

    if submitted:
        user = Bank.find_user(accno.strip(), int(pin) if pin.isdigit() else -1)

        if not user:
            st.error("Invalid account number or PIN.")
        elif amount <= 0:
            st.error("Amount must be greater than ₹0.")
        else:
            user["balance"] += amount
            Bank.update()
            st.success(f"₹{amount:,.2f} deposited successfully.")
            st.metric("Current Balance", f'₹{user["balance"]:,.2f}')


# =========================================================
# WITHDRAW
# =========================================================
elif menu == "💸 Withdraw Money":
    st.header("💸 Withdraw Money")

    with st.form("withdraw_form"):
        accno = st.text_input("Account Number")
        pin = st.text_input("PIN", type="password", max_chars=4)
        amount = st.number_input("Withdrawal Amount (₹)", min_value=1.0, step=100.0)

        submitted = st.form_submit_button(
            "💸 Withdraw",
            use_container_width=True,
        )

    if submitted:
        user = Bank.find_user(accno.strip(), int(pin) if pin.isdigit() else -1)

        if not user:
            st.error("Invalid account number or PIN.")
        elif amount > user["balance"]:
            st.error("Insufficient balance.")
        else:
            user["balance"] -= amount
            Bank.update()
            st.success(f"₹{amount:,.2f} withdrawn successfully.")
            st.metric("Remaining Balance", f'₹{user["balance"]:,.2f}')


# =========================================================
# ACCOUNT DETAILS
# =========================================================
elif menu == "👤 Account Details":
    st.header("👤 Account Details")

    with st.form("details_form"):
        accno = st.text_input("Account Number")
        pin = st.text_input("PIN", type="password", max_chars=4)

        submitted = st.form_submit_button(
            "🔍 Show Details",
            use_container_width=True,
        )

    if submitted:
        user = Bank.find_user(accno.strip(), int(pin) if pin.isdigit() else -1)

        if not user:
            st.error("No account found.")
        else:
            st.markdown("### Account Information")

            c1, c2 = st.columns(2)

            with c1:
                st.info(f'👤 **Name:** {user["name"]}')
                st.info(f'🎂 **Age:** {user["age"]}')
                st.info(f'📧 **Email:** {user["email"]}')

            with c2:
                st.info(f'🏦 **Account:** {user["AccountNo."]}')
                st.info(f'💰 **Balance:** ₹{user["balance"]:,.2f}')
                st.info(f'🔐 **PIN:** ****')


# =========================================================
# UPDATE DETAILS
# =========================================================
elif menu == "✏️ Update Details":
    st.header("✏️ Update Account Details")
    st.caption("You can update your name, email and PIN.")

    with st.form("update_form"):
        accno = st.text_input("Current Account Number")
        old_pin = st.text_input("Current PIN", type="password", max_chars=4)

        st.markdown("---")

        new_name = st.text_input("New Name")
        new_email = st.text_input("New Email")
        new_pin = st.text_input("New 4-Digit PIN", type="password", max_chars=4)

        submitted = st.form_submit_button(
            "💾 Update Details",
            use_container_width=True,
        )

    if submitted:
        user = Bank.find_user(
            accno.strip(),
            int(old_pin) if old_pin.isdigit() else -1,
        )

        if not user:
            st.error("Invalid account number or current PIN.")
        elif not new_name.strip() and not new_email.strip() and not new_pin:
            st.warning("Please enter at least one new detail.")
        elif new_pin and (not new_pin.isdigit() or len(new_pin) != 4):
            st.error("New PIN must contain exactly 4 digits.")
        else:
            if new_name.strip():
                user["name"] = new_name.strip()

            if new_email.strip():
                if "@" not in new_email:
                    st.error("Please enter a valid email.")
                    st.stop()
                user["email"] = new_email.strip()

            if new_pin:
                user["pin"] = int(new_pin)

            Bank.update()
            st.success("Account details updated successfully.")


# =========================================================
# DELETE ACCOUNT
# =========================================================
elif menu == "🗑️ Delete Account":
    st.header("🗑️ Delete Account")
    st.warning("⚠️ Account deletion is permanent.")

    with st.form("delete_form"):
        accno = st.text_input("Account Number")
        pin = st.text_input("PIN", type="password", max_chars=4)
        confirm = st.checkbox("I understand that this action cannot be undone.")

        submitted = st.form_submit_button(
            "🗑️ Delete Account",
            use_container_width=True,
        )

    if submitted:
        user = Bank.find_user(accno.strip(), int(pin) if pin.isdigit() else -1)

        if not user:
            st.error("Invalid account number or PIN.")
        elif not confirm:
            st.warning("Please confirm the deletion first.")
        else:
            Bank.data.remove(user)
            Bank.update()
            st.success("Account deleted successfully.")
