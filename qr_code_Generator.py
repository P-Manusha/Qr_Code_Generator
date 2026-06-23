import qrcode
import streamlit as st
st.header("Qr Code Generator")
st.write("Enter a link or a text data")
address=st.text_input("enter data")
img=qrcode.make(address)
type(img)
button1=st.button("Submit")
img.save("file.png")
if address:
    if button1:
        display=st.image("file.png")