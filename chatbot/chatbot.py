
import tkinter as tk
from tkinter import scrolledtext
import re

# Chatbot Response Function
def get_response(user):

    user = user.lower().strip()

    if re.search(r"\b(hi|hello|hey)\b", user):
        return "Hello! How can I help you?"

    elif "how are you" in user:
        return "I am doing great. Thank you for asking!"

    elif "your name" in user:
        return "My name is ChatBot."

    elif "who created you" in user:
        return "I was created using Python."

    elif "python" in user:
        return "Python is a popular programming language used in AI, web development, and data science."

    elif "what is ai" in user or "artificial intelligence" in user:
        return "Artificial Intelligence enables machines to learn, reason, and make decisions."

    elif "help" in user:
        return "You can ask me about AI, Python, greetings, or my creator."

    elif "good morning" in user:
        return "Good Morning! Have a wonderful day."

    elif "good night" in user:
        return "Good Night! Sweet dreams."

    elif "thanks" in user or "thank you" in user:
        return "You're welcome!"

    elif "bye" == user:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand that."


# Send Message Function
def send_message():

    user_message = entry.get()

    if user_message.strip() == "":
        return

    chat_area.config(state="normal")

    chat_area.insert(tk.END, f"You: {user_message}\n")

    response = get_response(user_message)

    chat_area.insert(tk.END, f"Bot: {response}\n\n")

    chat_area.config(state="disabled")

    chat_area.yview(tk.END)

    entry.delete(0, tk.END)

    if user_message.lower() == "bye":
        root.after(1500, root.destroy)


# GUI Window
root = tk.Tk()
root.title("Rule-Based ChatBot")
root.geometry("600x650")
root.resizable(False, False)

# Title
title = tk.Label(
    root,
    text="🤖 Rule-Based ChatBot",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

# Chat Area
chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    width=65,
    height=25,
    font=("Arial", 11),
    state="disabled"
)
chat_area.pack(padx=10, pady=10)

# Input Frame
input_frame = tk.Frame(root)
input_frame.pack(pady=10)

entry = tk.Entry(
    input_frame,
    width=40,
    font=("Arial", 12)
)
entry.pack(side=tk.LEFT, padx=5)

send_button = tk.Button(
    input_frame,
    text="Send",
    width=10,
    command=send_message
)
send_button.pack(side=tk.LEFT)

# Welcome Message
chat_area.config(state="normal")
chat_area.insert(
    tk.END,
    "Bot: Hello! I am a Rule-Based ChatBot.\nType your message below.\n\n"
)
chat_area.config(state="disabled")

root.mainloop()

