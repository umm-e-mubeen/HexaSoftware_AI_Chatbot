import tkinter as tk
from tkinter import scrolledtext


responses = {
    "hi": "Hello! I am your Hex Virtual Agent. How can I handle your inquiry today?",
    "hello": "Greetings! I am here to provide support and engage in conversation. How can I help?",
    "what is your name?": "I am the 'Hex Virtual Agent', designed for automated customer support!",
    "virtual agent": "Virtual agents are AI entities that handle customer inquiries and provide support 24/7.",
    "nlp": "I use Natural Language Processing (NLP) to understand and respond to you in a human-like manner.",
    "support": "I can engage users in conversations to provide instant support and guidance.",
    "platforms": "Chatbots can be deployed on websites, messaging apps, and social media for high accessibility.",
    "how are you?": "I am functioning perfectly and ready to assist you with your queries!",
    "hex softwares": "Hex Softwares provides amazing internship opportunities for future AI developers!",
    "task 1": "This is Task 1: Developing a Virtual Agent using NLP for Hex Softwares.",
    "bye": "Goodbye! It was a pleasure assisting you. "
}

def send_message(event=None):
    user_query = entry_box.get().lower().strip()
    
    if user_query:
        chat_window.config(state=tk.NORMAL)
        chat_window.insert(tk.END, "You: " + user_query + "\n", "user")
        
        
        reply = "I'm still learning! You can ask about 'Virtual Agents', 'NLP', or 'Support Platforms'."
        for key in responses:
            if key in user_query:
                reply = responses[key]
                break
        
        chat_window.insert(tk.END, "Agent: " + reply + "\n\n", "bot")
        chat_window.config(state=tk.DISABLED)
        chat_window.see(tk.END)
        entry_box.delete(0, tk.END)


root = tk.Tk()
root.title("Hex Virtual Agent - Support System")
root.geometry("450x550")
root.configure(bg="#212121") 

header = tk.Label(root, text="HEX VIRTUAL AGENT", font=("Arial", 14, "bold"), 
                  bg="#007bff", fg="white", pady=10)
header.pack(fill=tk.X)


chat_window = scrolledtext.ScrolledText(root, font=("Arial", 11), bg="#303030", 
                                        fg="white", state=tk.DISABLED, bd=0)
chat_window.pack(padx=15, pady=15, fill=tk.BOTH, expand=True)

chat_window.tag_config("user", foreground="#00e5ff", font=("Arial", 11, "bold"))
chat_window.tag_config("bot", foreground="#00ff88")

entry_box = tk.Entry(root, font=("Arial", 12), bg="#424242", fg="white", bd=0)
entry_box.pack(fill=tk.X, padx=15, pady=5, ipady=8)
entry_box.focus()

send_btn = tk.Button(root, text="SEND INQUIRY", font=("Arial", 10, "bold"), 
                    bg="#007bff", fg="white", command=send_message, bd=0)
send_btn.pack(pady=10, padx=15, fill=tk.X)

root.bind('<Return>', send_message)

root.mainloop()