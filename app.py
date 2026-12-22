import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv()

st.set_page_config(page_title="PromptOps", page_icon="⚙️")
st.title("⚙️ PromptOps")
st.write("Generative AI Prompt Optimizer + Automation Tool | Prompt Engineering | Gemini API")

api_key = st.sidebar.text_input("Gemini API Key", type="password") or os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-3.5-flash-lite")

    workflow = st.selectbox("Select Automation Workflow:",
        ["Daily Content Automation", "Auto Email Reply", "Blog to Social Media Automation"])

    user_input = st.text_area("Enter your input:", placeholder="Ex: AI Jobs in India / Customer mail: What is the price?")

    if st.button("🚀 Run PromptOps"):
        if user_input:
            with st.spinner("PromptOps is running..."):
                # Step 1: Optimize Prompt
                opt = model.generate_content(f"You are an Expert Prompt Engineer. Optimize this prompt with role, context, format, tone: {user_input}. Return only the optimized prompt.").text
                st.subheader("Step 1: Optimized Prompt")
                st.code(opt)

                # Step 2: Automation Output
                st.subheader("Step 2: Automation Output")
                if workflow == "Daily Content Automation":
                    blog = model.generate_content(f"{opt} Write a detailed blog post").text
                    st.markdown("### 📝 Blog"); st.write(blog)
                    social = model.generate_content(f"{opt} Write 3 tweets + 1 Instagram caption + hashtags").text
                    st.markdown("### 📱 Social Posts"); st.write(social)
                
                elif workflow == "Auto Email Reply":
                    reply = model.generate_content(f"{opt} Write a polite professional email reply in a friendly tone.").text
                    st.write(reply)
                
                else:
                    blog = model.generate_content(f"{opt} Write a blog post").text
                    st.markdown("### 📝 Blog"); st.write(blog)
                    linkedin = model.generate_content(f"Convert this blog to a LinkedIn post: {blog[:1000]}").text
                    st.markdown("### 💼 LinkedIn Post"); st.write(linkedin)
                
                st.success("✅ PromptOps Automation Completed!")
        else:
            st.warning("Please enter your input!")
else:
    st.warning("Please enter your API Key in the sidebar.")

