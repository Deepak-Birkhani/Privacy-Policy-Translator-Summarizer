# app/webapp.py

import os
import sys

# 🔹 Add project root to Python path so we can import src, models, etc.
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from src.pipeline import simplify_policy
from src.file_loader import read_uploaded_file 


def main():
    st.set_page_config(
        page_title="Privacy Policy Simplifier",
        page_icon="🛡️",
        layout="wide",
    )

    st.title("🛡️ Privacy Policy Simplifier")
    st.write(
        "Paste a complex privacy policy below, or upload a file, and "
        "I'll convert it into simpler, easier-to-understand language."
    )

    with st.sidebar:
        st.header("Settings")
        chunk_max_words = st.slider(
            "Max words per chunk",
            min_value=150,
            max_value=600,
            value=300,
            step=50,
        )
        chunk_overlap_words = st.slider(
            "Overlap words between chunks",
            min_value=0,
            max_value=150,
            value=50,
            step=10,
        )

        st.markdown("---")
        st.subheader("Upload file")
        uploaded_file = st.file_uploader(
            "Upload a privacy policy (.txt or .pdf)",
            type=["txt", "pdf"],
        )

    example_text = (
            "We value your privacy and are committed to protecting your personal "
    "information. This Privacy Policy explains how we collect, use, store, "
    "and share information when you access or use our website, mobile "
    "application, or related services.\n\n"

    "When you create an account or interact with our platform, we may collect "
    "personal data such as your name, email address, phone number, IP address, "
    "login credentials, and other information you choose to provide. We also "
    "automatically collect technical information including device identifiers, "
    "browser type, operating system, access timestamps, and usage patterns.\n\n"

    "The information we collect is used to operate and improve our services, "
    "personalize user experience, respond to support requests, communicate "
    "important updates, monitor usage trends, prevent fraud, and comply with "
    "legal obligations. We may also use aggregated data for research and "
    "analytics purposes.\n\n"

        "We do not sell your personal information. However, we may share data with "
    "trusted third‐party service providers such as hosting platforms, analytics "
    "providers, payment processors, and customer support tools. These parties "
    "are authorized to process data only as necessary to perform services on "
    "our behalf and are required to protect it.\n\n"
    )

    # Main text area (manual input)
    input_text = st.text_area(
        "Paste your privacy policy text here (or upload a file from the sidebar):",
        value=example_text,
        height=300,
    )

    # Decide which source to use when simplifying
    source_text = input_text

    file_text = ""
    if uploaded_file is not None:
        file_text = read_uploaded_file(uploaded_file)
        if file_text:
            source_text = file_text  # uploaded file takes priority
            with st.expander("📄 Preview uploaded file text"):
                st.write(file_text[:3000] + ("..." if len(file_text) > 3000 else ""))
        else:
            st.warning("Could not read text from the uploaded file.")

    if st.button("Simplify Policy"):
        if not source_text.strip():
            st.warning("Please paste some text or upload a valid file first.")
        else:
            with st.spinner("Simplifying, please wait..."):
                simplified = simplify_policy(
                    source_text,
                    chunk_max_words=chunk_max_words,
                    chunk_overlap_words=chunk_overlap_words,
                )

            st.subheader("✅ Simplified Version")
            # use markdown so bullet points render nicely
            st.markdown(simplified if simplified else "No output generated.")



if __name__ == "__main__":
    main()
