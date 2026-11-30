import streamlit as st
import speech_recognition as sr
import re
from datetime import datetime
from utils.helpers import save_expense

# ✅ Extract data from spoken input
def extract_expense_data(text):
    amount_match = re.search(r"\d+", text)
    category_match = re.search(r"for (\w+)", text)
    # Removing date match to default to today, since extracting a correct format 
    # without a strong parser might cause visualization issues with string dates.

    amount = int(amount_match.group()) if amount_match else None
    category = category_match.group(1).capitalize() if category_match else "Other"
    date_str = datetime.today().strftime("%Y-%m-%d")

    return amount, category, date_str


# ✅ Voice input + processing
def voice_to_text_input():
    st.subheader("🎤 Voice Input (Real)")

    if st.button("Start Listening"):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            st.info("Listening... Please speak now.")
            try:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            except sr.WaitTimeoutError:
                st.error("Listening timed out. Please try again.")
                return

        try:
            text = recognizer.recognize_google(audio)
            st.success(f"Recognized: {text}")

            # ➤ Parse the expense data
            amount, category, date = extract_expense_data(text)
            st.write("Parsed ➤", f"₹{amount}", category, date)

            # ➤ Save to CSV database
            if amount is not None:
                try:
                    save_expense(date, category, amount, f"Voice: '{text}'")
                    st.success("✅ Expense saved successfully!")
                except Exception as e:
                    st.error(f"❌ Failed to save: {e}")
            else:
                st.warning("⚠️ No amount detected. Please mention the amount like '500 for Food'")

        except sr.UnknownValueError:
            st.error("Could not understand audio.")
        except sr.RequestError:
            st.error("Could not reach speech recognition service.")
