import streamlit as st
import pandas as pd
from sql_analyst import generate_and_execute_sql
from schema import get_sqlite_schema, get_uploaded_sqlite_schema, get_postgresql_schema

# -------------------- Page Config -------------------- #
st.set_page_config(
    page_title="AI DataPilot",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={'About': "AI DataPilot - Your AI-powered SQL Assistant"}
)

# -------------------- Dark Theme Styling -------------------- #
st.markdown(
    """
    <style>
    .css-1d391kg {background-color: #0e1117;}
    .css-18e3th9 {background-color: #0e1117;}
    .stTextArea textarea {background-color: #1e1e1e; color: #ffffff;}
    .stButton>button {background-color: #4b4bff; color: white;}
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------- Header -------------------- #
st.title("AI DataPilot")
st.markdown(
    "<h4 style='color:#4b4bff;'>Your AI-powered SQL Analyst — Ask questions in natural language, execute, and visualize data seamlessly!</h4>",
    unsafe_allow_html=True
)

# -------------------- Step 1: Select Database -------------------- #
db_option = st.selectbox(
    "Select Database Type",
    ["Business SQLite", "Upload SQLite File", "PostgreSQL"]
)

schema = {}
db_config = {}

# -------------------- Step 2: Provide DB Info -------------------- #
if db_option == "Business SQLite":
    st.info("Using default business SQLite database.")
    schema = get_sqlite_schema()
    db_config = {"type": "sqlite", "path": "business_database.db"}

elif db_option == "Upload SQLite File":
    uploaded_file = st.file_uploader("Upload SQLite File", type=["db", "sqlite", "sqlite3"])
    if uploaded_file:
        with open("uploaded.db", "wb") as f:
            f.write(uploaded_file.getbuffer())
        schema = get_uploaded_sqlite_schema("uploaded.db")
        db_config = {"type": "sqlite", "path": "uploaded.db"}
    else:
        st.warning("Please upload a SQLite database file.")

elif db_option == "PostgreSQL":
    st.info("Connect to a PostgreSQL database")
    host = st.text_input("Host", "localhost")
    port = st.text_input("Port", "5432")
    user = st.text_input("User", "postgres")
    password = st.text_input("Password", type="password")
    database = st.text_input("Database Name")

    if all([host, port, user, password, database]):
        try:
            schema = get_postgresql_schema(host, port, user, password, database)
            db_config = {
                "type": "postgresql",
                "host": host,
                "port": port,
                "user": user,
                "password": password,
                "database": database
            }
            st.success("✅ PostgreSQL connection successful!")
        except Exception as e:
            st.error(f"❌ Connection failed: {e}")
    else:
        st.warning("Please fill in all PostgreSQL credentials.")

# -------------------- Step 3: FIXED & BEAUTIFUL SCHEMA UI -------------------- #
if schema:
    st.subheader("📋 Detected Schema")

    for table, cols in schema.items():
        with st.expander(f"📁 {table}", expanded=False):
            if cols:
                for col in cols:
                    st.markdown(f"- {col}")
            else:
                st.markdown("_No columns found_")

# -------------------- Step 4: Enter Query -------------------- #
user_query = st.text_area("Enter your query in natural language", height=100)

# -------------------- Step 5: Generate + Execute -------------------- #
if st.button("Generate SQL & Execute"):
    if not user_query:
        st.warning("Please enter a query first!")
    elif not schema:
        st.warning("No schema loaded. Please select a database and load schema first!")
    else:
        with st.spinner("Generating SQL and executing query..."):
            try:
                generated_sql, result = generate_and_execute_sql(user_query, schema, db_config)

                st.subheader("💡 Generated SQL")
                st.code(generated_sql, language="sql")

                st.subheader("📊 Query Result")
                if isinstance(result, dict) and "columns" in result:
                    df = pd.DataFrame(result["rows"], columns=result["columns"])
                    st.dataframe(df, use_container_width=True)
                elif isinstance(result, dict) and "affected_rows" in result:
                    st.success(f"{result['affected_rows']} rows affected.")
                else:
                    st.error(result)

            except Exception as e:
                st.error(f"Error: {e}")
