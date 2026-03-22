import streamlit as st
import pandas as pd
from frontend.api_client import fetch_expenses, create_expense, delete_expense, fetch_categories, categorize_expense_ai

def show():
    st.title("Expense Tracker")

    categories = fetch_categories()
    if not categories:
        st.warning("No categories found. Adding expenses might fail if categories don't exist in DB.")
        # We could add an interface to add categories here, but we'll assume they exist or can be None

    # Load categories mapping
    cat_map = {c['name']: c['id'] for c in categories} if categories else {}
    cat_names = list(cat_map.keys())

    # Form to add expense
    with st.expander("➕ Add New Expense", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            title = st.text_input("Expense Title/Description")
            amount = st.number_input("Amount (₹)", min_value=0.01, step=0.01)
        
        with col2:
            category_name = st.selectbox("Category", ["Auto-Categorize with AI"] + cat_names)
            date = st.date_input("Date")
            
        if st.button("Add Expense"):
            if not title or amount <= 0:
                st.error("Please provide a valid title and amount.")
            else:
                final_cat_id = None
                
                # Auto categorization logic
                if category_name == "Auto-Categorize with AI" and categories:
                    ai_cat = categorize_expense_ai(title)
                    # If AI returns a category not in DB, fallback to first category or None
                    if ai_cat in cat_map:
                        final_cat_id = cat_map[ai_cat]
                        st.info(f"AI Auto-categorized as: {ai_cat}")
                    else:
                        st.warning(f"AI suggested '{ai_cat}' but it's not in our DB. Please add it manually.")
                elif category_name != "Auto-Categorize with AI":
                    final_cat_id = cat_map[category_name]
                    
                success = create_expense(title, amount, final_cat_id, str(date))
                if success:
                    st.success("Expense added perfectly!")
                    st.rerun()
                else:
                    st.error("Failed to add expense.")

    # Display Expenses
    st.subheader("Recent Expenses")
    expenses = fetch_expenses()
    if expenses:
        df = pd.DataFrame(expenses)
        df['date'] = pd.to_datetime(df['date']).dt.strftime('%Y-%m-%d')
        
        # Display as a clean dataframe
        display_df = df[['date', 'title', 'amount', 'category_id']].copy()
        display_df['amount'] = display_df['amount'].apply(lambda x: f"₹{x:,.2f}")
        display_df.columns = ['Date', 'Title', 'Amount', 'Category ID']
        st.dataframe(display_df, use_container_width=True)
        
        # Delete functionalilty
        expense_to_delete = st.selectbox("Select Expense to Delete (by ID)", df['id'].tolist())
        if st.button("Delete Selected"):
            if delete_expense(expense_to_delete):
                st.success("Deleted!")
                st.rerun()
            else:
                st.error("Could not delete.")
    else:
        st.info("No records to show.")
