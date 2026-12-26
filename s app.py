%%writefile app.py

import streamlit as st

st.set_page_config(
    page_title="Deepak Shopping Store",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ DEEPAK SHOPPING STORE")
st.subheader("Welcome to Online Shopping!")

st.text_input("🔍 Search Products")

products = {
    "Smart Watch": 1500,
    "Headphones": 1000,
    "Smart Phone": 12000,
    "Laptop": 45000
}

if "cart" not in st.session_state:
    st.session_state.cart = []

st.header("Our Products")

for name, price in products.items():

    with st.container(border=True):
        st.subheader(name)
        st.write(f"Price: ₹{price}")

        if st.button(f"Add {name} to Cart"):
            st.session_state.cart.append(
                {"name": name, "price": price}
            )
            st.success(f"{name} added to cart!")

st.header("🛒 Shopping Cart")

total = 0

for item in st.session_state.cart:
    st.write(f"{item['name']} - ₹{item['price']}")
    total += item["price"]

st.subheader(f"Total Amount: ₹{total}")

if st.button("Clear Cart"):
    st.session_state.cart = []
    st.rerun()
