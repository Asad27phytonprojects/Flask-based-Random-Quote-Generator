🌟 Random Quote Generator (Flask Edition)

This is a Flask-based Random Quote Generator web app that displays motivational and inspiring quotes fetched from an online API.
It also allows users to save their name, which is stored locally in a file and displayed instantly on the webpage — creating a personalized experience every time you visit.

🚀 Features

🧠 Fetches random quotes from DummyJSON API

💾 Saves your name locally in a file (Names.txt)

💬 Displays your name instantly after saving (no page reload)

🎨 Clean and light-blue themed responsive design

⚙️ Built with Flask, HTML, CSS, and JavaScript

📂 Project Structure
quote-generator/
│
├── app.py
├── Names.txt
├── templates/
│   └── index.html
└── static/
    └── style.css

🛠️ Installation & Setup

Clone this repository

git clone https://github.com/yourusername/quote-generator.git
cd quote-generator


Install dependencies

pip install flask requests tqdm


Run the app

python app.py


Open in your browser

http://127.0.0.1:5000/

🖼️ Preview

A light blue, clean, and centered layout with a quote box, generate button, and name input field.
Each click gives you a new quote with the author’s name — and saving your name makes the page greet you personally.

💡 Future Enhancements

Add user login for multiple users

Store data in a database instead of a local file

Add categories for quotes (e.g., motivational, funny, life)

📜 API Used

DummyJSON Quotes API
https://dummyjson.com/quotes

🧑‍💻 Author

Asadullah Khan
“Learning never stops — keep coding and keep growing!”
