import streamlit as st
import sqlite3
import pandas as pd
from groq import Groq

# -----------------------------
# Configure Groq Client
# -----------------------------
import os

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# -----------------------------
# Database Schema
# -----------------------------
SCHEMA = """
Tables:

MEMBER
- MEMBER_ID
- MEMBER_NAME
- AGE

DEPENDENT
- DEPENDENT_ID
- MEMBER_ID
- DEPENDENT_NAME
"""

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="AI SQL Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI SQL Assistant")
st.write(
    "Ask questions in plain English and generate SQL automatically."
)

# -----------------------------
# User Input
# -----------------------------
question = st.text_input(
    "Ask a question",
    placeholder="Get member details and dependent details"
)

# -----------------------------
# Generate SQL
# -----------------------------
if st.button("Generate SQL"):

    if not question.strip():
        st.warning("Please enter a question.")
        st.stop()

    prompt = f"""
You are an expert SQL developer.

Database Schema:

{SCHEMA}

Instructions:
1. Generate SQLite SQL only.
2. Return ONLY SQL.
3. Do not explain.
4. Do not use markdown.
5. Use joins when needed.
6. Generate only SELECT queries.

User Request:
{question}
"""

    try:

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        sql_query = (
            response
            .choices[0]
            .message
            .content
            .strip()
        )

        # Remove markdown if model returns it
        sql_query = sql_query.replace("```sql", "")
        sql_query = sql_query.replace("```", "")
        sql_query = sql_query.strip()

        st.session_state["sql_query"] = sql_query

    except Exception as e:
        st.error(f"Groq Error: {str(e)}")

# -----------------------------
# Display SQL
# -----------------------------
if "sql_query" in st.session_state:

    st.subheader("Generated SQL")

    st.code(
        st.session_state["sql_query"],
        language="sql"
    )

    # -------------------------
    # Execute Query
    # -------------------------
    if st.button("Execute Query"):

        try:

            query = st.session_state["sql_query"]

            # Security Check
            allowed_keywords = [
                "SELECT"
            ]

            if not query.upper().startswith(
                tuple(allowed_keywords)
            ):
                st.error(
                    "Only SELECT queries are allowed."
                )
                st.stop()

            conn = sqlite3.connect("sample.db")

            df = pd.read_sql_query(
                query,
                conn
            )

            st.success(
                "Query executed successfully!"
            )

            st.subheader("Results")

            st.dataframe(
                df,
                use_container_width=True
            )

            # CSV Download
            csv = df.to_csv(
                index=False
            )

            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name="query_result.csv",
                mime="text/csv"
            )

            conn.close()

        except Exception as e:
            st.error(
                f"Execution Error: {str(e)}"
            )

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption(
    "AI SQL Assistant powered by Groq + Streamlit"
)