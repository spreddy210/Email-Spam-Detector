import pickle
import streamlit as st
from sklearn.feature_extraction.text import CountVectorizer
with open(r"C:\Users\spred\Documents\files\email.pkl",'rb') as f:
    model = pickle.load(f) 

with open(r"C:\Users\spred\Documents\files\bow.pkl",'rb') as file:
    bow_model = pickle.load(file)
st.title("Email :green[Spam] or :red[Ham]")
mail = st.text_input("Enter you mail")
if mail:
    if st.button("click here"):
        st.success("you entedred mail successfully" + "✅")
        mail1 = []
        mail1.append(mail)
        text = bow_model.transform(mail1).toarray()
        result = model.predict(text)
        st.success("your mail is :" + result)

else:
    st.write("Please enter email")



