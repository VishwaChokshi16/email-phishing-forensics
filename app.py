import streamlit as st
from email import policy
from email.parser import BytesParser

st.set_page_config(page_title="Email Phishing Forensics Analyzer", page_icon="🔎")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
:root { --ink:#172b4d; }
.stApp { background:radial-gradient(ellipse at 8% 5%,#dceaff 0,transparent 33%),radial-gradient(ellipse at 92% 20%,#d9f5ef 0,transparent 32%),#f5f8fc; color:var(--ink); font-family:'DM Sans',sans-serif; }
.block-container { max-width:980px; padding-top:2.2rem; padding-bottom:4rem; }
@keyframes arrive { from { opacity:0; transform:translateY(16px); } to { opacity:1; transform:translateY(0); } }
@keyframes glow { 0%,100% { box-shadow:0 14px 38px #173f7020; } 50% { box-shadow:0 18px 46px #2864dc38; } }
.hero { position:relative; overflow:hidden; padding:2.4rem 2.5rem; border-radius:26px; color:white; background:linear-gradient(115deg,#172b55 0%,#285dcc 58%,#20a89a 120%); box-shadow:0 14px 38px #173f7020; animation:arrive .7s ease-out both,glow 8s ease-in-out 1s infinite; }
.hero:after { content:''; position:absolute; width:240px; height:240px; right:-70px; top:-120px; border-radius:50%; border:1px solid #ffffff30; box-shadow:0 0 0 24px #ffffff0c,0 0 0 50px #ffffff08; }
.hero h1 { color:white; font-family:'Manrope',sans-serif; font-size:2.25rem; line-height:1.16; margin:0; letter-spacing:-.04em; }
.hero p { color:#e5efff; font-size:1.02rem; margin:.8rem 0 0; max-width:680px; }
.stMarkdown,[data-testid="stFileUploader"],[data-testid="stCode"] { animation:arrive .55s ease-out both; }
[data-testid="stFileUploader"] { background:#ffffffd9; border:1px solid #dce6f1; border-radius:18px; padding:1rem 1.1rem; box-shadow:0 8px 22px #25456b0b; transition:transform .2s ease,box-shadow .2s ease; }
[data-testid="stFileUploader"]:hover { transform:translateY(-2px); box-shadow:0 12px 28px #25456b16; }
h2,h3 { color:var(--ink); font-family:'Manrope',sans-serif; letter-spacing:-.025em; }
[data-testid="stCode"] pre { border:1px solid #e1e9f2; border-radius:16px; background:#f0f5fb; }
[data-testid="stAlert"] { border-radius:14px; }
@media (prefers-reduced-motion:reduce) { *,*::before,*::after { animation:none!important; transition:none!important; scroll-behavior:auto!important; } }
</style>
""", unsafe_allow_html=True)

st.markdown('''<div class="hero"><h1>🔎 Email and Phishing Attack<br>Digital Forensics Analyzer</h1><p>Upload a saved email file to inspect its headers and message content.</p></div>''', unsafe_allow_html=True)
st.write("This tool displays email details for investigation. It does not determine whether a message is malicious.")

uploaded_file = st.file_uploader("Choose an .eml email file", type=["eml"])

if uploaded_file is not None:
    try:
        message = BytesParser(policy=policy.default).parsebytes(uploaded_file.getvalue())
        st.subheader("Email details")
        st.write("**From:**", message.get("From", "(not provided)"))
        st.write("**To:**", message.get("To", "(not provided)"))
        st.write("**Date:**", message.get("Date", "(not provided)"))
        st.write("**Subject:**", message.get("Subject", "(not provided)"))
        st.subheader("Raw headers")
        st.code("".join(f"{name}: {value}\n" for name, value in message.items()))
        st.subheader("Message body")
        body = message.get_body(preferencelist=("plain",))
        if body:
            st.text(body.get_content())
        else:
            st.info("No plain text body was found.")
    except Exception as error:
        st.error(f"Could not parse this email file: {error}")
