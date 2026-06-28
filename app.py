"""
============================================================
  CodeAlpha Basic Chatbot
  Flask Web Application
  Author  : CodeAlpha Intern
  Version : 2.0
============================================================
"""

from flask import Flask, render_template, request, jsonify
from datetime import datetime
import random

app = Flask(__name__)

# ─────────────────────────────────────────────
#  CHATBOT RESPONSES — if-elif logic
# ─────────────────────────────────────────────

def get_response(user_input):
    """Rule-based chatbot function using if-elif."""

    msg = user_input.lower().strip()

    # Greetings
    if any(word in msg for word in ["hello", "hi", "hey", "assalam", "salam", "howdy"]):
        responses = ["Hi there! 👋 How can I help you?", "Hello! 😊 Nice to meet you!", "Hey! What's up? 😄"]
        return random.choice(responses)

    # How are you
    elif any(word in msg for word in ["how are you", "how r you", "kaisa", "you okay", "hows it going"]):
        responses = ["I'm doing great, thanks for asking! 😊", "I'm fine! Ready to chat! 🤖", "All good here! How about you? 😄"]
        return random.choice(responses)

    # Name
    elif any(word in msg for word in ["your name", "who are you", "what are you", "tumhara naam"]):
        return "I'm AlphaBot 🤖 — your CodeAlpha AI assistant!"

    # Help
    elif any(word in msg for word in ["what can you do", "help", "commands", "options"]):
        return "I can chat with you! Try: hello, how are you, jokes, time, date, tech fact, AI info, best language, tips, bye 😊"

    # Joke
    elif any(word in msg for word in ["joke", "funny", "laugh", "haha", "lol"]):
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs! 🐛😂",
            "Why did the Python programmer wear glasses? Because he couldn't C! 😂",
            "How do you comfort a JavaScript bug? You console it! 😄",
            "A SQL query walks into a bar and asks two tables: Can I join you? 😂",
            "Why do Java developers wear glasses? Because they don't C#! 😄",
        ]
        return random.choice(jokes)

    # Time
    elif any(word in msg for word in ["time", "what time", "current time"]):
        now = datetime.now().strftime("%I:%M %p")
        return f"Current time is ⏰ {now}"

    # Date
    elif any(word in msg for word in ["date", "today", "what day"]):
        today = datetime.now().strftime("%A, %B %d %Y")
        return f"Today is 📅 {today}"

    # Weather
    elif any(word in msg for word in ["weather", "temperature", "mausam"]):
        return "I can't check live weather, but I hope it's sunny wherever you are! ☀️"

    # Age
    elif any(word in msg for word in ["how old", "your age", "age"]):
        return "I'm just a few lines of Python code old! 🐍😄"

    # Thank you
    elif any(word in msg for word in ["thanks", "thank you", "shukriya", "thx", "ty"]):
        return "You're welcome! 😊 Happy to help anytime!"

    # Goodbye
    elif any(word in msg for word in ["bye", "goodbye", "see you", "later", "khuda hafiz", "alvida"]):
        responses = ["Goodbye! 👋 Have a great day!", "See you later! 😊 Take care!", "Bye bye! Come back anytime! 👋"]
        return random.choice(responses)

    # Love / Feelings
    elif any(word in msg for word in ["love", "like you", "you're great", "awesome"]):
        return "Aww, that's sweet! 😊 I like chatting with you too!"

    # Sad
    elif any(word in msg for word in ["sad", "unhappy", "depressed", "upset", "crying"]):
        return "I'm sorry to hear that 😢 Remember, every cloud has a silver lining! You got this! 💪"

    # Happy
    elif any(word in msg for word in ["happy", "great", "amazing", "wonderful", "excited"]):
        return "That's awesome! 🎉 Keep spreading the positivity! 😊"

    # Tech Facts
    elif any(word in msg for word in ["tech", "technology", "fact", "facts"]):
        facts = [
            "💡 The first computer bug was an actual bug — a moth found in a relay of the Harvard Mark II computer in 1947!",
            "💡 There are over 700 programming languages in the world today!",
            "💡 The first website ever created is still online: info.cern.ch 🌐",
            "💡 Python was named after Monty Python, not the snake! 🐍",
            "💡 About 90% of the world's data was created in just the last 2 years!",
        ]
        return random.choice(facts)

    # AI & Machine Learning
    elif any(word in msg for word in ["ai", "artificial intelligence", "machine learning", "ml", "deep learning"]):
        return "🤖 AI is transforming the world! Machine Learning lets computers learn from data without being explicitly programmed. Python is the #1 language for AI/ML! 🐍"

    # Web Development
    elif any(word in msg for word in ["web", "website", "frontend", "backend", "html", "css", "javascript"]):
        responses = [
            "🌐 Web Development has two sides: Frontend (what users see) and Backend (server logic). Flask handles the backend perfectly!",
            "💻 HTML structures the page, CSS styles it, JavaScript makes it interactive — and Flask powers the backend! 🚀",
            "🌐 Fun fact: There are over 1.9 billion websites on the internet today!"
        ]
        return random.choice(responses)

    # Database
    elif any(word in msg for word in ["database", "sql", "mysql", "mongodb", "data"]):
        return "🗄️ Databases store and organize data! SQL databases like MySQL use tables, while NoSQL databases like MongoDB use documents. Both are essential for web apps!"

    # GitHub
    elif any(word in msg for word in ["git", "github", "version control", "repository", "repo"]):
        return "💻 Git is a version control system that tracks changes in your code. GitHub hosts your repositories online — every developer needs it! Always commit your work! 🔧"

    # Career in Tech
    elif any(word in msg for word in ["career", "job", "developer", "software engineer", "salary"]):
        return "💼 Software development is one of the best careers! Python developers earn great salaries. Focus on: Data Structures, Algorithms, Projects & GitHub portfolio! 🚀"

    # Tips for beginners
    elif any(word in msg for word in ["beginner", "start", "learn", "how to learn", "tips"]):
        tips = [
            "🎯 Tip: Start with Python — it's simple, powerful and in high demand!",
            "🎯 Tip: Build projects, not just tutorials. Projects show real skills!",
            "🎯 Tip: Code every day — even 30 minutes a day makes a huge difference!",
            "🎯 Tip: Join communities like GitHub, Stack Overflow and Reddit to learn faster!",
        ]
        return random.choice(tips)

    # Best language
    elif any(word in msg for word in ["best language", "which language", "what language", "language to learn"]):
        return "🏆 For beginners: Python! For web: JavaScript! For apps: Flutter/Dart! For AI/ML: Python again! Python is literally everywhere 🐍"

    # VS Code
    elif any(word in msg for word in ["vs code", "vscode", "editor", "ide", "visual studio"]):
        return "💻 VS Code is the most popular code editor in the world! It's free, fast and has amazing extensions. You're already using it — great choice! 🎯"

    # Cybersecurity
    elif any(word in msg for word in ["cyber", "security", "hacking", "ethical hacking"]):
        return "🔐 Cybersecurity is one of the fastest growing fields in tech! Ethical hackers find vulnerabilities to make systems safer. Python is widely used in cybersecurity too!"

    # Python
    elif any(word in msg for word in ["python", "programming", "code", "coding"]):
        return "Python is amazing! 🐍 It's one of the best languages to learn. Keep coding! 💻"

    # CodeAlpha
    elif any(word in msg for word in ["codealpha", "internship", "intern"]):
        return "CodeAlpha is a great platform to learn and grow! 🚀 Keep up the good work!"

    # Default
    else:
        responses = [
            "Hmm, I didn't understand that 🤔 Try: hello, joke, time, tech fact, AI info, tips, bye",
            "I'm not sure about that 😅 Type 'help' to see what I can do!",
            "Interesting! But I'm still learning 🤖 Try asking something else!"
        ]
        return random.choice(responses)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data       = request.get_json()
    user_msg   = data.get("message", "").strip()

    if not user_msg:
        return jsonify({"response": "Please type something! 😊"})

    bot_response = get_response(user_msg)
    timestamp    = datetime.now().strftime("%I:%M %p")

    return jsonify({
        "response":  bot_response,
        "timestamp": timestamp,
    })


if __name__ == "__main__":
    app.run(debug=True)