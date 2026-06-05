# TechBlog - Interactive Blogging Platform

![TechBlog Banner](https://images.unsplash.com/photo-1499951360447-b19be8fe80f5?q=80&w=2070&auto=format&fit=crop)

A premium, highly interactive blogging platform built with Django. TechBlog offers a modern user interface, advanced author analytics, and AI-powered tools designed to provide a state-of-the-art experience for writers and readers alike.

## ✨ Features

- **Dynamic Modern UI:** Fully responsive interface with floating animations, glassmorphism, and a robust Native Dark Mode powered by Bootstrap 5.
- **Advanced Data Analytics:** Interactive dashboards for authors using **Chart.js**. Visualize your post performance, including views, likes, and comments over time.
- **Simulated AI Assistant:** Features an "AI Auto-Summarize" tool that parses long articles and automatically generates concise excerpts for your blogs.
- **Full Social Engagement:** Readers can Like, Bookmark, and Comment on articles. Includes nested comment replies and dynamic view counters.
- **Robust Author Controls:** Dedicated author dashboards, easy edit/delete controls directly from the reading page, and comprehensive profile management.

## 🛠️ Tech Stack

- **Backend:** Python, Django, SQLite
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla), Bootstrap 5.3
- **Data Visualization:** Chart.js
- **Animations:** Animate.css

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

You will need Python 3.8+ installed on your machine.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR-USERNAME/techblog.git
   cd techblog
   ```

2. **Create a virtual environment (Optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Database Migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create a Superuser (Admin account):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the Development Server:**
   ```bash
   python manage.py runserver
   ```

7. **Access the Site:**
   Open your browser and navigate to `http://127.0.0.1:8000/`.

## 📸 Screenshots

Here is a glimpse of the TechBlog platform in action:

**1. Hero Section & Search**
![Hero Section](screenshots/hero.png)

**2. Explore Categories & Trending Now**
![Categories Section](screenshots/categories.png)

**3. Latest Posts & Footer**
![Latest Posts Section](screenshots/posts.png)

## 🤝 Contributing
Contributions, issues, and feature requests are welcome!

## 📝 License
This project is open source and available under the [MIT License](LICENSE).
