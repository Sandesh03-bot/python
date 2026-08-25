import streamlit as st

qno = [
    "1. What number comes next in the series: 2, 4, 8, 16, ...?",
    "2. If you rearrange the letters 'CIFAIPC,' you would have the name of: City, Animal, Ocean, River",
    "3. Which one of the five is least like the other: Dog, Mouse, Lion, Snake, Elephant",
    "4. If you have three apples and you take away two, how many do you have?",
    "5. What is the missing number in the sequence: 1, 3, 6, 10, __?",
    "6. Which word does not belong with the others? Inch, Kilogram, Centimeter, Yard",
    "7. If a train leaves the station at 3 PM traveling at 60 mph, what time will it arrive at a station 180 miles away?",
    "8. What is the next letter in the series: A, C, E, G, ...?",
    "9. If you multiply this number by 2, you get 16. What is the number?",
    "10. Which of the following is the odd one out? Red, Blue, Green, Carrot"
]

answer = [
    "32", "ocean", "snake", "1", "15",
    "kilogram", "6pm", "i", "8", "carrot"
]

prize = [1000,5000,10000,50000,100000,500000,1000000,5000000,10000000,70000000]

# Keep track
if "i" not in st.session_state:
    st.session_state.i = 0
    st.session_state.total_win = 0
    st.session_state.answered = False
    st.session_state.last_result = ""
    st.session_state.reset_input = ""

st.title("🎮 Quiz Game")

# Game is running
if st.session_state.i < len(qno):
    st.write(qno[st.session_state.i])
    
    # Input with dynamic key that resets when question index changes
    answer_input = st.text_input("Your answer:", value=st.session_state.reset_input, key=f"q{st.session_state.i}")

    if st.button("Submit") and not st.session_state.answered:
        if answer_input.casefold() == answer[st.session_state.i].casefold():
            st.session_state.total_win += prize[st.session_state.i]
            st.session_state.last_result = f"✅ You are correct! You won: Rs. {prize[st.session_state.i]}"
        else:
            st.session_state.last_result = "❌ Nope! You are incorrect. You lost the game."
        st.session_state.answered = True

    if st.session_state.answered:
        st.write(st.session_state.last_result)

        if st.session_state.last_result.startswith("✅"):
            if st.button("Next Question"):
                st.session_state.i += 1
                st.session_state.answered = False
                st.session_state.last_result = ""
                st.session_state.reset_input = ""
        else:
            st.write(f"Your total amount is: Rs. {st.session_state.total_win}")
            if st.button("Play Again"):
                st.session_state.i = 0
                st.session_state.total_win = 0
                st.session_state.answered = False
                st.session_state.last_result = ""
                st.session_state.reset_input = ""

# Quiz finished
else:
    st.write("🎉 You finished the quiz!")
    st.write(f"🏆 Your total winnings: Rs. {st.session_state.total_win}")
    if st.button("Play again"):
        st.session_state.i = 0
        st.session_state.total_win = 0
        st.session_state.answered = False
        st.session_state.last_result = ""
        st.session_state.reset_input = ""