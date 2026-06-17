# ============================================================
#   BASIC CHATBOT — CodeAlpha Python Internship
#   Author: CodeAlpha Intern
# ============================================================

import random
import datetime
import os

BOT_NAME = "CodeBot"

# ── Response knowledge base ───────────────────────────────────────
KB = {
    # greetings
    ("hello","hi","hey","hii","helo","hiya","sup","wassup"): [
        "Hey there! 👋 How can I help you today?",
        "Hello! 😊 What's on your mind?",
        "Hi! Great to see you! How are you doing?",
    ],
    ("good morning","gm","morning"): [
        "Good morning! ☀️ Hope your day is amazing!",
        "Morning! Rise and shine! 🌅",
    ],
    ("good evening","good afternoon","good night","gn"): [
        "Good evening! 🌆 Hope your day went well!",
        "Good night! 🌙 Sweet dreams! 😴",
    ],

    # how are you
    ("how are you","how r u","how are u","how do you do","hows it going","how's it going"): [
        "I'm doing great, thanks! 🤖 How about you?",
        "All systems running smoothly! 😄 You?",
        "Fantastic! Ready to chat. How are YOU?",
    ],
    ("i am fine","i am good","i am great","im fine","im good","doing well"): [
        "Awesome! 🎉 Glad to hear that!",
        "That's wonderful! 😊 Keep smiling!",
    ],
    ("i am not good","i am sad","not well","not good","feeling bad"): [
        "I'm sorry to hear that. 😔 Want to talk about it?",
        "Aww, I hope things get better soon! 💙",
    ],

    # about bot
    ("what is your name","whats your name","who are you","your name"): [
        f"I'm {BOT_NAME} 🤖 — your Python-powered chatbot!",
        f"They call me {BOT_NAME}! Built with Python for CodeAlpha internship.",
    ],
    ("what can you do","help","commands","options"): [
        "I can: chat 💬 | tell time/date 🕐 | tell jokes 😂 | answer questions ❓\nJust type naturally!",
    ],
    ("who made you","who created you","who built you"): [
        "I was built by a CodeAlpha intern using Python! 🐍",
        "A Python developer made me as part of CodeAlpha internship! 💻",
    ],

    # time / date — handled dynamically below
    ("time","what time","current time","what is the time","what's the time"): ["__TIME__"],
    ("date","what date","today's date","what is the date","what day is it"): ["__DATE__"],
    ("day","what day","which day"): ["__DAY__"],

    # jokes
    ("joke","tell me a joke","make me laugh","funny"): [
        "Why do programmers prefer dark mode? Because light attracts bugs! 🐛😂",
        "Why was the Python snake confused? It had too many loops! 🐍😂",
        "A SQL query walks into a bar and asks two tables: 'Can I JOIN you?' 😂",
        "I told my computer I needed a break. Now it won't stop sending KitKat ads! 😂",
        "Why do Java developers wear glasses? Because they don't C#! 👓😄",
    ],

    # python / coding
    ("python","what is python"): [
        "Python 🐍 is an amazing, beginner-friendly programming language. I'm built with it!",
        "Python is great for web dev, data science, automation, and AI! Love it! 🐍",
    ],
    ("coding","programming","code"): [
        "Coding is awesome! 💻 Keep practicing — you'll get better every day!",
        "Every expert was once a beginner. Keep coding! 🚀",
    ],

    # codealpha
    ("codealpha","code alpha"): [
        "CodeAlpha is a great software company offering amazing internships! 🚀",
        "CodeAlpha internships are hands-on and practical. Great learning! 💼",
    ],

    # compliments / thanks
    ("thank you","thanks","thx","ty"): [
        "You're welcome! 😊 Happy to help!",
        "Anytime! 🌟 That's what I'm here for!",
    ],
    ("you are great","you are good","you are awesome","great bot","nice bot"): [
        "Aww, thank you! 😊 You're awesome too!",
        "That means a lot! 🌟 You made my day!",
    ],

    # farewells
    ("bye","goodbye","see you","later","cya","take care"): [
        "Goodbye! 👋 Come back anytime!",
        "See you later! Take care! 😊",
        "Bye! It was great chatting with you! 🌟",
    ],
}

# Flatten KB into a lookup dict: keyword → responses
LOOKUP = {}
for keys, responses in KB.items():
    for k in keys:
        LOOKUP[k] = responses

DEFAULT = [
    "Hmm, I'm not sure about that. 🤔 Try asking differently!",
    "Interesting! I don't have an answer for that yet. 😅",
    "I'm still learning! Ask about Python, jokes, time, or just say hi! 😊",
    "That's outside my knowledge. Type 'help' to see what I can do! 🤖",
]

EXIT_WORDS = {"bye","goodbye","exit","quit","see you","cya","later"}

# ── Response engine ───────────────────────────────────────────────
def get_response(text: str) -> str:
    clean = text.lower().strip().rstrip("?!.")

    # Dynamic responses
    now = datetime.datetime.now()
    for key, resp in LOOKUP.items():
        if key in clean:
            if resp == ["__TIME__"]:
                return f"The current time is ⏰ {now.strftime('%I:%M %p')}"
            if resp == ["__DATE__"]:
                return f"Today's date is 📅 {now.strftime('%B %d, %Y')}"
            if resp == ["__DAY__"]:
                return f"Today is 📅 {now.strftime('%A')}"
            return random.choice(resp)

    return random.choice(DEFAULT)

def is_exit(text: str) -> bool:
    return text.lower().strip().rstrip("?!.") in EXIT_WORDS

# ── Main chat loop ────────────────────────────────────────────────
def main():
    history = []
    os.system("cls" if os.name == "nt" else "clear")

    print("=" * 48)
    print(f"   🤖  Welcome to {BOT_NAME}!")
    print("   CodeAlpha Python Internship Project")
    print("=" * 48)
    print("   Type 'help' for commands | 'bye' to exit\n")

    while True:
        try:
            user = input("  You     : ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n  Interrupted. Goodbye! 👋")
            break

        if not user:
            continue

        response = get_response(user)
        history.append((user, response))
        print(f"  {BOT_NAME} : {response}\n")

        if is_exit(user):
            break

    # Offer to save chat
    if history:
        save = input("  💾 Save chat history? (yes/no): ").strip().lower()
        if save in ("yes", "y"):
            fname = f"chat_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(fname, "w") as f:
                f.write(f"{BOT_NAME} Chat Log\n")
                f.write(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 40 + "\n\n")
                for u, b in history:
                    f.write(f"You    : {u}\n{BOT_NAME}: {b}\n\n")
            print(f"  ✅  Saved to '{fname}'\n")

if __name__ == "__main__":
    main()
