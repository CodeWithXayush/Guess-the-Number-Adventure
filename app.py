import streamlit as st
import random

# Page config
st.set_page_config(page_title="Guess the Number 🎮", page_icon="🎯")

# Title
st.title("🎯 Guess the Number Adventure")
st.write("I'm thinking of a number between 1 and 100 🤔")

# Initialize session state
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False

# Input
guess = st.number_input("Enter your guess:", min_value=1, max_value=100, step=1)

# Button
if st.button("Submit Guess"):
    if not st.session_state.game_over:
        st.session_state.attempts += 1

        if guess < st.session_state.number:
            st.warning("Too Low ⬇️")
        elif guess > st.session_state.number:
            st.warning("Too High ⬆️")
        else:
            st.success(f"🎉 Correct! You guessed in {st.session_state.attempts} attempts!")
            score = max(100 - st.session_state.attempts * 10, 10)
            st.info(f"🏆 Your Score: {score}")
            st.session_state.game_over = True

# Restart Button
if st.button("Restart Game 🔄"):
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.experimental_rerun()
