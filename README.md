# 🎬 Netflix Clone (Flask Full Stack Project)

A Netflix-inspired movie streaming platform built using **Flask, HTML, CSS, JavaScript, Bootstrap, and SQLite**. This project includes authentication, personalized movie recommendations, admin dashboard, watchlist, favorites, ratings, trending movies, and more.

---

## 🚀 Features

### 👤 User Features

* User Signup & Login Authentication
* Secure Password Hashing
* Personalized Homepage
* Search Movies
* Watchlist System
* Favorite Movies
* Continue Watching Section
* Top Rated Movies
* Trending Movies
* Personalized Recommendations
* Genre-wise Movie Sections
* Movie Details Page
* Rating System
* Responsive UI

### 🛠️ Admin Features

* Admin Dashboard
* Add Movies
* Edit Movies
* Delete Movies
* Analytics Dashboard
* Total Users Count
* Total Movies Count
* Ratings Analytics
* Most Watched Movie
* Top Rated Movie

---

## 🧠 Personalized Features

This project includes recommendation logic:

### 🔥 Trending Movies

Movies are displayed based on watch count from users.

### ⭐ Top Rated Movies

Movies are ranked based on average user ratings.

### 🎯 Recommended For You

Movie recommendations are generated based on the user’s watching history and preferred genres.

### 🍿 Continue Watching

Recently watched movies are shown for logged-in users.

---

## 🛠️ Tech Stack

### Frontend

* HTML5
* CSS3
* JavaScript
* Bootstrap

### Backend

* Flask (Python)

### Database

* SQLite
* SQLAlchemy ORM

### Authentication

* Flask Sessions
* Werkzeug Password Hashing

---

## 📂 Project Structure

```bash
Netflix-clone/
│── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
│
│── templates/
│   ├── index.html
│   ├── login.html
│   ├── signup.html
│   ├── movie_details.html
│   ├── profile.html
│   ├── admin_dashboard.html
│   ├── add_movie.html
│   └── edit_movie.html
│
│── app.py
│── database.db
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/netflix-clone.git
```

### 2️⃣ Navigate to Project Folder

```bash
cd netflix-clone
```

### 3️⃣ Create Virtual Environment

```bash
python -m venv venv
```

### 4️⃣ Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

### 5️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 6️⃣ Run Application

```bash
python app.py
```

---

## 🌐 Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

---

## 📸 Screenshots

### Homepage

<img width="1919" height="1016" alt="image" src="https://github.com/user-attachments/assets/7822afb6-e3b5-49d1-a70a-32a257340436" />

### Movie Details Page

<img width="1919" height="1013" alt="image" src="https://github.com/user-attachments/assets/8b3aa6ae-b380-4ca4-afa8-b0afd6d0cf4d" />


### Login / Signup

<img width="1919" height="1023" alt="image" src="https://github.com/user-attachments/assets/bafa248d-f33f-463b-97ca-c1854559643f" />


---

## 🔐 Admin Access

Admin users can:

* Add Movies
* Edit Movies
* Delete Movies
* View Analytics Dashboard

To make a user an admin:

```python
user.is_admin = True
db.session.commit()
```

---

## 🎯 Future Improvements

* Better Recommendation System
* Advanced Search Filters
* Movie Trailer API Integration
* Pagination
* Improved Mobile Responsiveness
* Better Animations and UI Polish

---

## 📚 What I Learned

Through this project, I learned:

* Flask Routing
* Database Management using SQLAlchemy
* Authentication & Session Management
* CRUD Operations
* Full Stack Development
* Backend Integration with Frontend
* Recommendation Logic
* Responsive UI Design
* Project Structuring & Debugging

---

## 👨‍💻 Author

**Nidhi Deshpande**

Built as a full-stack learning project to practice **Flask backend development, authentication, and full-stack integration**.

---

## ⭐ Support

If you like this project, consider giving it a **star ⭐ on GitHub**.
