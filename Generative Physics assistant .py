#Creating a generative physics assistant using Groq
import streamlit as st
from groq import Groq
#intizialing groq using api key
client= Groq(api_key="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")
def chatbot_mode():
    print("Welcome to Generative Physics assistant!(Groq-powered Chatbot)")
    print("\n Physics Chatbot mode (type 'exit' to end the chat)\n")
    while True:
        user_input = input("You: ")
        if user_input.lower()=="exit":
            break

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an AI tutor for Physics. Explain concepts with simple examples."},
                {"role": "user", "content": user_input}
            ],
            max_tokens=300
        )
        answer = response.choices[0].message.content
        print(f"AI Tutor: {answer}\n")

def flashcard_mode():
    print("\n Physics Flashcard mode (type 'exit' to go back) \n")
    while True:
        topic = input("Enter a Physics topic :")
        if topic.lower() == "exit":
            break


        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an assistant that creates simple flashcards for students.Format output as \nQ : question \nA : answer\n---"},
                {"role": "user", "content": f"Create 5 flashcards about {topic}."}
            ],
            max_tokens=500
        )

        flashcards = response.choices[0].message.content
        print(f"\nGenerated Flashcards :\n")
        print(flashcards)
        print("\n" + "="*50 + "\n")


def main():
    while True:
        print("\n Generative Physics assistant")
        print("1. Chatbot mode")
        print("2. Flashcard mode")
        print("3. Exit")

        choice = input("Choose an option (1/2/3):")
        if choice == "1":
           chatbot_mode()
        elif choice == "2":
            flashcard_mode()
        elif choice == "3":
            print("👋 Goodbye!") 
            break
        else:
            print("❌ Invalid choice, try again.")
    
if __name__ == "__main__":
    main()
    import streamlit as st
from groq import Groq

# 🔑 Your API key (make sure it's set in your environment for security)
client = Groq(api_key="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")

# 🎴 Example Flashcards
flashcards = [
    {"question": "⚡ What is Newton's Second Law?", "answer": "Force = mass × acceleration"},
    {"question": "🌍 What is the acceleration due to gravity on Earth?", "answer": "≈ 9.8 m/s²"},
    {"question": "🔦 What is the speed of light?", "answer": "≈ 3 × 10^8 m/s"},
    {"question": "🎸 What is the unit of frequency?", "answer": "Hertz (Hz)"},
]

# 🌟 Streamlit App
st.set_page_config(page_title="AI Physics Tutor", page_icon="🤖")
st.title("🤖 AI Physics Tutor")
st.write("Ask physics questions, practice with flashcards, and learn step by step!")

# --- Chatbot Section ---
st.header("💬 Chatbot")
user_input = st.text_input("Ask me a physics question:")

if user_input:
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # ✅ Groq supported model
        messages=[
            {"role": "system", "content": "You are a helpful physics tutor."},
            {"role": "user", "content": user_input},
        ],
    )
    st.success(response.choices[0].message.content)

# --- Flashcards Section ---
st.header("🎴 Flashcards")
if "card_index" not in st.session_state:
    st.session_state.card_index = 0
    st.session_state.show_answer = False

card = flashcards[st.session_state.card_index]

st.subheader(card["question"])

if st.session_state.show_answer:
    st.info(card["answer"])

col1, col2, col3 = st.columns(3)
if col1.button("👀 Show Answer"):
    st.session_state.show_answer = True
if col2.button("➡️ Next"):
    st.session_state.card_index = (st.session_state.card_index + 1) % len(flashcards)
    st.session_state.show_answer = False
if col3.button("⬅️ Back"):
    st.session_state.card_index = (st.session_state.card_index - 1) % len(flashcards)
    st.session_state.show_answer = False

# --- Goodbye Section ---
st.markdown("---")
st.write("✨ Keep learning, future physicist! 🚀")
