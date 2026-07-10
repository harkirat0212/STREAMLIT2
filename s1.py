#python -m pip install streamlit

import streamlit as st
# st.set_page_config(page_title="Mera page",page_icon=":heart:",layout="centered")
st.set_page_config(page_title="Mera page",page_icon="🐈‍⬛",layout="wide")
st.title("Aapna code dekho mere kyo dekh rahe ho")
# st.header("This is a header")
# st.subheader("This is a subheader")
# st.text("This is a text")
# st.write("This is a write") #same as print
# st.markdown("This is a markdown")  #we can use html tags in markdown
# st.latex(r'a^2 + b^2 = c^2')
# st.code("import streamlit as st",language="python")
# st.caption("This is a caption")
# st.page_link(page="https://www.youtube.com/",label="Click here to go to youtube")
# a=st.button("Click me")
# if a:
#     st.write("hurrey")
# st.file_uploader("Upload a file")

# st.video("vid.mp4")

# st.audio("aud.mp3")
# st.image("image.png",width=300,caption="This is a cat")

#Lets make a reg form

name=st.text_input("Enter your name")
email=st.text_input("Enter your email",placeholder="eg abc@gmail.com")
password=st.text_input("Enter your password",type="password")
phone=st.number_input("Enter your phone number",placeholder="eg 1234567890")
dob=st.date_input("Enter your date of birth")
time=st.time_input("Enter your time")
address=st.text_area("Enter your address")
gender=st.radio("Select your gender",("Male","Female","Other"))
rating=st.slider("Rate our service",min_value=1,max_value=5)
city=st.selectbox("Select city you want to work in?",("Delhi","Mumbai","Bangalore","Chennai"))
hobbies=st.multiselect("Select your hobbies",("Reading","Writing","Coding","Gaming"))
color=st.color_picker("Select your favorite color")
image=st.file_uploader("Upload your image",type=["jpg","png","jpeg"])
check=st.checkbox("I agree to the terms and conditions")
btn=st.button("Submit")
if btn:
    if name and email and password:
        st.write("Name:",name)
        st.success("Form submitted successfully")
        st.info("We will contact you soon")
        st.balloons()
        st.snow()
    else:
        st.error("Please fill all the required fields")
        st.warning("Name, Email and Password are required fields")
