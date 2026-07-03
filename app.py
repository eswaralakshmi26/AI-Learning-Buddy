import streamlit as st
from google import genai

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(
    page_title="AI Learning Buddy",
    page_icon="🎓",
    layout="centered"
)

# -------------------------------
# Configure Gemini API
# -------------------------------
client = genai.Client(
    api_key=st.secrets["GOOGLE_API_KEY"]
)

MODEL_NAME = "gemini-2.5-flash"

# -------------------------------
# Page Title
# -------------------------------
st.title("🎓 AI Learning Buddy - Eswari")
st.write("Learn smarter with your AI Buddy!")

# -------------------------------
# Session State
# -------------------------------
if "quiz" not in st.session_state:
    st.session_state.quiz = ""

if "feedback" not in st.session_state:
    st.session_state.feedback = ""

if "quiz_generated" not in st.session_state:
    st.session_state.quiz_generated = False


# -------------------------------
# Helper Function
# -------------------------------
def generate_response(prompt):
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    return response.text


# -------------------------------
# User Inputs
# -------------------------------
topic = st.text_input("📚 Enter a Topic")

option = st.selectbox(
    "🎯 Choose Activity",
    [
        "Explain Concept",
        "Real-Life Example",
        "Generate Quiz",
        "Ask Anything"
    ]
)

# -------------------------------
# Generate Button
# -------------------------------
if st.button("🚀 Generate"):

    if topic.strip() == "":
        st.warning("Please enter a topic.")

    else:

        if option == "Explain Concept":

            prompt = f"""
Explain {topic} in simple language for a beginner.

Include:

- Definition

- Why it is important

- One simple example.
"""

        elif option == "Real-Life Example":

            prompt = f"""
Give one simple real-life example of {topic}.
"""

        elif option == "Generate Quiz":

            if st.session_state.quiz_generated:
                st.info("Quiz already generated below.")
                st.stop()

            prompt = f"""
Create exactly 5 multiple-choice questions on {topic}.

Rules:

- Four options (A, B, C, D)

- Do NOT reveal answers.

- Number every question.

- Wait for the student's answers.
"""

        else:

            prompt = topic

        try:

            with st.spinner("Generating..."):

                result = generate_response(prompt)

            if option == "Generate Quiz":

                st.session_state.quiz = result
                st.session_state.quiz_generated = True

            else:

                st.subheader("📖 AI Response")
                st.write(result)

        except Exception as e:

            st.error(f"Error: {e}")

# -------------------------------
# Quiz Section
# -------------------------------
if st.session_state.quiz_generated:

    st.divider()

    st.subheader("📝 Quiz")

    st.write(st.session_state.quiz)

    answers = st.text_area(
        "Enter your answers",
        placeholder="Example: 1-B, 2-C, 3-A, 4-D, 5-B"
    )

    if st.button("✅ Submit Answers"):

        if answers.strip() == "":
            st.warning("Please enter your answers.")

        else:

            evaluation_prompt = f"""
You are an AI Tutor.

Here is the quiz:

{st.session_state.quiz}

Student Answers:

{answers}

Evaluate each question.

For every question provide:

✔ Correct or Incorrect

✔ Correct Answer

✔ Explanation

✔ Why the other options are incorrect

Finally provide:

- Score out of 5

- Strengths

- Mistakes

- Learning Tips
"""

            try:

                with st.spinner("Evaluating..."):

                    feedback = generate_response(evaluation_prompt)

                st.session_state.feedback = feedback

            except Exception as e:

                st.error(f"Error: {e}")

# -------------------------------
# Feedback Section
# -------------------------------
if st.session_state.feedback:

    st.divider()

    st.subheader("📊 Feedback")

    st.write(st.session_state.feedback)