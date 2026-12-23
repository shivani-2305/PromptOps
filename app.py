import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="PromptOps", page_icon="⚙️")
st.title("⚙️ PromptOps")
st.write("Generative AI Prompt Optimizer + Automation Tool")

# Get API key from sidebar or .env file
api_key = st.sidebar.text_input("Gemini API Key", type="password") or os.getenv("GEMINI_API_KEY")

# Scoring function - checks clarity, length, and structure
def get_score(prompt):
    score = 0
    if len(prompt) > 20:
        score += 30
    if len(prompt) > 60:
        score += 20
    for word in ["you are", "act as", "context", "example", "format", "tone", "step", "target"]:
        if word in prompt.lower():
            score += 10
    if score > 100:
        score = 100
    return score

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")

    workflow = st.selectbox("Select Automation Workflow:",
        ["Daily Content Automation", "Auto Email Reply", "Blog to Social Media Automation"])

    user_input = st.text_area("Enter your input:", placeholder="Example: About AI Jobs / Customer email: What is the price?")

    if st.button("🚀 Run PromptOps"):
        if user_input:
            with st.spinner("PromptOps is running..."):
                # Step 0: Original Score
                old_score = get_score(user_input)
                st.subheader("Step 0: Prompt Score")
                st.progress(old_score / 100)
                st.write(f"**Your Original Prompt Score: {old_score}/100**")

                # Step 1: Optimized Prompt
                opt = model.generate_content(f"You are Expert Prompt Engineer. Optimize this prompt with role, context, format, tone: {user_input}. Return only optimized prompt.").text
                st.subheader("Step 1: Optimized Prompt")
                st.code(opt)

                # Step 1.5: Improved Score
                new_score = get_score(opt)
                st.subheader("Step 1.5: Improved Score")
                st.progress(new_score / 100)
                st.write(f"**Improved Prompt Score: {new_score}/100**")
                st.success(f"Score Improved: {old_score} -> {new_score} (+{new_score - old_score})")

                # Step 2: Automation Output
                st.subheader("Step 2: Automation Output")
                if workflow == "Daily Content Automation":
                    blog = model.generate_content(f"{opt} Write detailed blog").text
                    st.markdown("### 📝 Blog")
                    st.write(blog)
                    social = model.generate_content(f"{opt} Write 3 tweets + 1 Instagram caption + hashtags").text
                    st.markdown("### 📱 Social Posts")
                    st.write(social)

                elif workflow == "Auto Email Reply":
                    reply = model.generate_content(f"{opt} Write polite professional email reply, friendly tone.").text
                    st.write(reply)

                else:
                    blog = model.generate_content(f"{opt} Write blog").text
                    st.markdown("### 📝 Blog")
                    st.write(blog)
                    linkedin = model.generate_content(f"Convert to LinkedIn post: {blog[:1000]}").text
                    st.markdown("### 💼 LinkedIn Post")
                    st.write(linkedin)

                st.success("✅ PromptOps Automation Done!")
        else:
            st.warning("Please enter your input.")
else:
    st.warning("Please enter your API Key in the sidebar.")
