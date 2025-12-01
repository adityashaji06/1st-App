import streamlit as st
import math

st.set_page_config(page_title="Scientific Calculator", page_icon="🧮")

st.title("🧮 Scientific Calculator")

st.write("A simple scientific calculator built with **Streamlit**.")

# -----------------------------
# Helper function for evaluation
# -----------------------------

allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}

def safe_eval(expr):
    try:
        return eval(expr, {"__builtins__": {}}, allowed_names)
    except Exception:
        return "Error"

# -----------------------------
# Calculator UI
# -----------------------------
expr = st.text_input("Enter expression:", "")

if st.button("Calculate"):
    result = safe_eval(expr)
    st.success(f"**Result:** {result}")

# Quick function buttons
st.subheader("Common Functions")

cols = st.columns(4)

functions = [
    "sin(", "cos(", "tan(", 
    "log(", "sqrt(", "pi", 
    "e", "**2", "**3"
]

for index, func in enumerate(functions):
    with cols[index % 4]:
        if st.button(func):
            st.session_state.setdefault("expr", "")
            st.session_state["expr"] = st.session_state.get("expr", "") + func
            st.experimental_rerun()

# Display on-screen "input"
st.text_input("Expression Preview:", value=st.session_state.get("expr", ""), key="expr_output")
