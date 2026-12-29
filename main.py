import streamlit as st


st.title("Contact Form")

# Create the form
with st.form("contact_form", clear_on_submit=True):
    name = st.text_input("Name")
    email = st.text_input("Email")
    contact_no = st.text_input("Contact No")
    
    # Every form must have a submit button
    submitted = st.form_submit_button("Submit")

# Handle form submission
if submitted:
    if name and email and contact_no:
        contact_details = {
            "name": name,
            "email": email,
            "contact_no": contact_no
        }
        st.success("Contact saved!")
        st.write(contact_details)
    else:
        st.warning("Please fill in all fields.")
