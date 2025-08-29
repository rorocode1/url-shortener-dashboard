# URL Shortener Dashboard

**Transform long URLs into short, shareable links with a sleek, interactive dashboard.**  
This full-stack project demonstrates a strong grasp of Python, Flask, SQLAlchemy, and Streamlit, combining backend data management with a clean frontend interface. Perfect for showcasing practical full-stack skills to recruiters.

---

## Features

- Shorten any URL into a compact, shareable link
- View previously shortened URLs in a clean, interactive dashboard
- Full-stack implementation: **Flask backend** + **Streamlit frontend**
- Data persistence using **SQLite** via SQLAlchemy
- Generates unique short URLs using **shortuuid**
- Easily extendable for additional features like analytics or authentication

---

## Tech Stack

- **Backend:** Python, Flask, Flask-SQLAlchemy
- **Frontend:** Streamlit
- **Database:** SQLite (via SQLAlchemy)
- **Utilities:** shortuuid for generating short URLs

---

## Installation

1. Clone the repository:
   ```bash
   git clone <your-repo-link>
   cd url_shortener_dashboard
Create and activate a virtual environment:

bash
Copy code
py -m venv .venv
& .\.venv\Scripts\Activate.ps1   # Windows PowerShell
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Usage
Start the Flask backend:

bash
Copy code
python app.py
This runs the backend at: http://127.0.0.1:5000

Start the Streamlit dashboard:

bash
Copy code
streamlit run dashboard.py
Open the dashboard in your browser.

Interact with the app:

Enter a URL to shorten

View all previously shortened URLs and their corresponding short links

How it Works
Backend (Flask):

Receives URLs from the frontend

Generates a unique short ID using shortuuid

Stores the mapping in SQLite via SQLAlchemy

Frontend (Streamlit):

Provides a user-friendly interface to enter URLs

Displays shortened URLs in real time

Retrieves previously shortened URLs from the backend