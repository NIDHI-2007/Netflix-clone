from flask import Flask,render_template,redirect,session,request,jsonify,flash,url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash,check_password_hash
from datetime import datetime
from sqlalchemy import func
import os

app = Flask(__name__)
UPLOAD_FOLDER = ("static/images")
app.config ["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.secret_key = "netflix_secret_key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(100),nullable=False)
    email = db.Column(db.String(100),unique=True,nullable=False)
    password=db.Column(db.String(200),nullable=False)
    is_admin = db.Column(db.Boolean,nullable=False)

class Watchlist(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(100),nullable=False)
    movie_title = db.Column(db.String(200),nullable=False)
    poster=db.Column(db.String(200),nullable=False)

class Rating(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(100),nullable=False)
    movie_title = db.Column(db.String(200),nullable=False)
    rating = db.Column(db.Integer,nullable=False)

class ContinueWatching(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(100),nullable=False)
    movie_title = db.Column(db.String(200),nullable=False)
    poster = db.Column(db.String(200),nullable=False)
    watched_at = db.Column(db.DateTime,default = datetime.utcnow)

class Movie(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    title = db.Column(db.String(200),nullable=False)
    poster = db.Column(db.String(200),nullable=False)
    year = db.Column(db.Integer,nullable=False)
    rating = db.Column(db.Float,nullable=False)
    genre = db.Column(db.String(200),nullable=False)
    description = db.Column(db.Text,nullable=False)
    trailer = db.Column(db.String(500),nullable=False)

class Favorite(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(100))
    movie_title = db.Column(db.String(100))
    poster = db.Column(db.String(200))

@app.route("/seed-movies")
def seed_movies():
    if Movie.query.first():
        return ("Movies already exist!")

    movies = [
        Movie(
            title="Stranger Things",
            poster="image1.webp",
            year=2016,
            rating=8.7,
            genre="Sci-Fi",
            description="A group of kids uncover supernatural mysteries.",
            trailer="https://www.youtube.com/embed/b9EkMc79ZSU"
        ),

        Movie(
            title="Money Heist",
            poster="image2.webp",
            year=2017,
            rating=8.2,
            genre="Crime",
            description="A criminal mastermind plans the biggest heist.",
            trailer="https://www.youtube.com/embed/_InqQJRqGW4"
        ),

        Movie(
            title="Wednesday",
            poster="image3.webp",
            year=2022,
            rating=8.1,
            genre="Fantasy",
            description="Wednesday Addams joins Nevermore Academy.",
            trailer="https://www.youtube.com/embed/Di310WS8zLk"
        ),

        Movie(
            title="Squid Game",
            poster="image4.jpg",
            year=2021,
            rating=8.0,
            genre="Thriller",
            description=
            "Hundreds compete in deadly games for money.",
            trailer=
            "https://www.youtube.com/embed/oqxAJKy0ii4"
        ),

        Movie(
            title="Dark",
            poster="image5.webp",
            year=2017,
            rating=8.7,
            genre="Mystery",
            description="A mystery unfolds across multiple timelines.",
            trailer="https://www.youtube.com/embed/ESEUoa-mz2c"
        ),

        Movie(
            title="Lucifer",
            poster="image6.webp",
            year=2016,
            rating=8.1,
            genre="Fantasy",
            description="The devil leaves hell and runs a nightclub.",
            trailer="https://www.youtube.com/embed/X4bF_quwNtw"
        ),

        Movie(
            title="The Witcher",
            poster="image7.webp",
            year=2019,
            rating=8.0,
            genre="Action",
            description="A monster hunter struggles with destiny.",
            trailer="https://www.youtube.com/embed/ndl1W4ltcmg"
        ),

        Movie(
            title="Narcos",
            poster="image8.webp",
            year=2015,
            rating=8.8,
            genre="Crime",
            description="The rise of Pablo Escobar and drug wars.",
            trailer="https://www.youtube.com/embed/xl8zdCY-abw"
        ),

        Movie(
            title="All of Us Are Dead",
            poster="image9.webp",
            year=2022,
            rating=7.5,
            genre="Horror",
            description="Students trapped in a zombie outbreak.",
            trailer="https://www.youtube.com/embed/IN5TD4VRcSM"
        ),

        Movie(
            title="Peaky Blinders",
            poster="image10.webp",
            year=2013,
            rating=8.8,
            genre="Drama",
            description="A gangster family rises in Birmingham.",
            trailer="https://www.youtube.com/embed/oVzVdvGIC7U"
        )
    ]

    db.session.add_all(movies)
    db.session.commit()
    return "All Movies Added!"

@app.route("/")
def home():
    username = session.get("username")
    search = request.args.get("search", "").lower()
    if search:
        filtered_movies = (
            Movie.query.filter(
                Movie.title.ilike(
                    f"%{search}%"
                )
            ).all()
        )
    else:
        filtered_movies = (
            Movie.query.all()
        )

    watchlist_movies = []
    if "user" in session:
        watchlist = Watchlist.query.filter_by(
            username=session["user"]
        ).all()

        watchlist_movies = [
            movie.movie_title
            for movie in watchlist
        ]

    genres = {}
    for movie in filtered_movies:
        genre = movie.genre
        if genre not in genres:
            genres[genre] = []
        genres[genre].append(movie)

    continue_watching = []
    if "user" in session:
        continue_watching = (
            ContinueWatching.query.filter_by(
                username=session["user"]
            )
            .order_by(
                ContinueWatching.watched_at.desc()
            )
            .limit(5)
            .all()
        )

    trending_movies = (
        db.session.query(
            ContinueWatching.movie_title,
            ContinueWatching.poster,
            func.count(
                ContinueWatching.id
            ).label("watch_count")
        )

        .group_by(
            ContinueWatching.movie_title
        )

        .order_by(
            func.count(ContinueWatching.id).desc()
        )

        .limit(5)
        .all()
    )

    top_rated_movies = []
    movies = Movie.query.all()
    movie_scores = []
    for movie in movies:
        ratings = (
            Rating.query.filter_by(
                movie_title=movie.title
            ).all()
        )

        if ratings:
            average_rating = (
                sum(
                    rating.rating
                    for rating in ratings
                ) / len(ratings)
            )
            movie_scores.append((movie, average_rating))

    movie_scores.sort(key=lambda x:x[1],reverse=True)
    top_rated_movies = [movie[0] for movie in movie_scores[:10]]

    recommended_movies = []

    if "user" in session:
        watched_movies = (
            ContinueWatching.query.filter_by(
                username=session["user"]
            ).all()
        )

        genre_count = {}
        for watched in watched_movies:
            movie = (
                Movie.query.filter_by(
                    title=watched.movie_title
                ).first()
            )

            if movie:
                genre = movie.genre
                if genre not in genre_count:
                    genre_count[genre] = 0

                genre_count[genre] += 1
        favorite_genres = sorted(
            genre_count,
            key=genre_count.get,
            reverse=True
        )[:2]

        for genre in favorite_genres:
            genre_movies = (
                Movie.query.filter_by(
                    genre=genre
                ).all()
            )

            for movie in genre_movies:
                if movie not in recommended_movies:
                    recommended_movies.append(
                        movie
                    )

    recommended_movies = (recommended_movies[:10])

    favorite_movies = []
    if "user" in session:
        favorite_movies = (
            Favorite.query.filter_by(
                username=session["user"]
            ).all()
        )

    return render_template(
        "index.html",
        movies=filtered_movies,
        username=username,
        watchlist_movies=watchlist_movies,
        genres = genres,
        continue_watching=continue_watching,
        trending_movies= trending_movies,
        top_rated_movies=top_rated_movies,
        recommended_movies=recommended_movies,
        favorite_movies = favorite_movies
    )

@app.route("/favorite/<title>")
def add_favorites(title):
    if "user" not in session:
        return redirect("/login")

    movie = (
        Movie.query.filter_by(
            title=title
        ).first()
    )

    existing = (
        Favorite.query.filter_by(
            username=session["user"],
            movie_title=title
        ).first()
    )

    if not existing:
        favorite = (
            Favorite(
                username=session["user"],
                movie_title=title,
                poster=movie.poster
            )
        )

        db.session.add(favorite)
        db.session.commit()
    return redirect("/")

@app.route("/profile")
def profile():
    if "user" not in session:
        return redirect("/login")
    
    username = session["user"]
    total_ratings = (
        Rating.query.filter_by(
            username=username
        ).count()
    )

    watchlist_count = (
        Watchlist.query.filter_by(
            username=username
        ).count()
    )

    continue_count = (
        ContinueWatching.query.filter_by(
            username=username
        ).count()
    )

    recent_movies = (
        ContinueWatching.query.filter_by(
            username=username
        ).order_by(
            ContinueWatching.watched_at.desc()
        ).limit(5).all()
    )

    recent_ratings = (
        Rating.query.filter_by(
            username=username
        ).limit(5).all()
    )

    context = {
        "username":username,
        "total_ratings":total_ratings,
        "watchlist_count":watchlist_count,
        "continue_count":continue_count,
        "recent_movies":recent_movies,
        "recent_ratings":recent_ratings
    }

    return render_template(
        "profile.html",
        **context
    )

@app.route("/register",methods=["GET","POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password=request.form["password"]

        existing_username = (
            User.query.filter_by(
                username=username
            ).first()
        )

        if existing_username:
            flash("Username already exists","danger")
            return redirect("/register")
        
        existing_email = (
            User.query.filter_by(
                email=email
            ).first()
        )

        if existing_email:
            flash("Email already exists","danger")
            return redirect("/register")
        
        hashed_password = generate_password_hash(password)

        new_user = User(
            username=username,
            email=email,
            password=hashed_password,
            is_admin=(email == "admin@gmail.com" and password=="admin123")
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful","success")
        return redirect("/login")
    
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(
            email=email
        ).first()

        if user and check_password_hash(
            user.password,
            password
        ):
            session["user"] = (user.email)

            session["username"] = (user.username)
            return redirect("/")
        else:
            flash(
                "Invalid Email or Password",
                "danger"
            )

        return redirect("/login")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop(
        "user",
        None
    )

    session.pop(
        "username",
        None
    )
    return redirect("/")

@app.route("/add_to_watchlist/<movie_title>",methods=["POST"])
def add_to_watchlist(movie_title):
    if "user" not in session:
        return jsonify({
            "success":False
        })

    movie = (
        Movie.query.filter_by(
            title=movie_title
        ).first()
    )

    if movie:

        existing_movie = (Watchlist.query
            .filter_by(
                username=session["user"],
                movie_title=movie.title
            ).first()
        )

        if existing_movie:
            db.session.delete(existing_movie)
            db.session.commit()

            return jsonify({
                "success":True,
                "status":"removed"
            })

        else:
            new_movie = (Watchlist(
                    username=session["user"],
                    movie_title=movie.title,
                    poster=movie.poster
                )
            )

            db.session.add(new_movie)
            db.session.commit()

            return jsonify({
                "success":True,
                "status":"added"
            })

    return jsonify({
        "success":False
    })

@app.route("/rate_movie/<movie_title>",methods=["POST"])
def rate_movie(movie_title):
    if "user" not in session:
        return jsonify({"success":False})
    
    data = request.get_json()
    rating_value= int(data["rating"])

    existing_rating = (
        Rating.query.filter_by(
            username=session["user"],
            movie_title=movie_title
        ).first()
    )

    if existing_rating:
        existing_rating.rating = (
            rating_value
        )
    else:
        new_rating = Rating(
            username = session["user"],
            movie_title= movie_title,
            rating=rating_value
        )

        db.session.add(new_rating)
    db.session.commit()
    return jsonify({
        "success":True
    })

@app.route("/get-started",methods=["POST"])
def get_started():
    email = request.form.get("email")

    if not email:
        flash("Please enter an email","danger")
        return redirect(url_for("home"))
    
    flash(f"Great! Continue registration with {email}")
    return redirect(url_for("register"))
    
@app.route("/watchlist")
def watchlist():
    if "user" not in session:
        return redirect("/login")
    saved_movies = Watchlist.query.filter_by(
        username=session["user"]
    ).all()

    return render_template(
        "watchlist.html",
        saved_movies=saved_movies
    )

@app.route("/remove_from_watchlist/<int:id>")
def remove_from_watchlist(id):
    movie = Watchlist.query.get(id)
    if movie:
        db.session.delete(movie)
        db.session.commit()

    return redirect("/watchlist")

@app.route("/movie/<title>")
def movie_details(title):
    selected_movie = (
        Movie.query.filter_by(
            title=title
        ).first()
    )
    
    if not selected_movie:
        return "Movie not found"
    
    if "user" in session:
        existing_movie = (
            ContinueWatching.query.filter_by(
                username=session["user"],
                movie_title=selected_movie.title
            ).first()
        )

        if existing_movie:
            existing_movie.watched_at = (
                datetime.utcnow()
            )
        else:
            watched_movie = (
                ContinueWatching(
                    username=session["user"],
                    movie_title=selected_movie.title,

                    poster=selected_movie.poster
                )
            )

            db.session.add(
                watched_movie
            )
        
        db.session.commit()
    
    recommended_movies = []
    selected_genre = (selected_movie.genre)
    selected_rating = float(selected_movie.rating)
    all_movies= (
        Movie.query.all()
    )

    for movie in all_movies:
        if (movie.title==selected_movie.title):
            continue
        score = 0

        if (movie.genre==selected_genre):
            score += 5

        movie_rating = float(
            movie.rating
        )

        if abs(movie_rating-selected_rating) <= 1:
            score += 3

        recommended_movies.append(
            {
                "movie":movie,
                "score":score
            }
        )

    recommended_movies = sorted(
        recommended_movies,key=lambda x: x["score"],reverse=True
    )

    recommended_movies = [
        item["movie"]
        for item in recommended_movies[:5]
    ]

    return render_template(
        "movie_details.html",
        movie=selected_movie,
        recommended_movies=recommended_movies
    )

@app.route("/admin/add-movie",methods=["GET","POST"])
def add_movie():
    if "user" not in session:
        return redirect("/login")
    
    user = (
        User.query.filter_by(
            email = session["user"]
        ).first()
    )

    if not user.is_admin:
        flash("Acess Denied","danger")
        return redirect("/")
    
    if request.method == "POST":
        poster_file = (
            request.files["poster"]
        )
        filename = (poster_file.filename)
        poster_file.save(
            os.path.join(
                app.config["UPLOAD_FOLDER"],
                filename
            )
        )
        movie = Movie(
            title=request.form["title"],
            poster=filename,
            year = int(
                request.form["year"]
            ),
            rating=float(request.form["rating"]),
            genre=request.form["genre"],
            description=request.form["description"],
            trailer=request.form["trailer"]
        )

        db.session.add(movie)
        db.session.commit()

        flash("Movie Added Successfully","success")

        return redirect("/admin/dashboard")
    return render_template("add_movie.html")
   
@app.route("/admin/dashboard")
def admin_dashboard():
    if "user" not in session:
        return redirect("/login")

    user = (
        User.query.filter_by(
            email=session["user"]
        ).first()
    )

    if not user.is_admin:
        flash("Access Denied","danger")
        return redirect("/")

    all_movies = (
        Movie.query.all()
    )

    total_users = (
        User.query.count()
    )

    total_movies = (
        Movie.query.count()
    )

    total_ratings = (
        Rating.query.count()
    )

    most_watched = (
        db.session.query(
            ContinueWatching.movie_title,
            func.count(
                ContinueWatching.id
            ).label(
                "watch_count"
            )
        )

        .group_by(
            ContinueWatching.movie_title
        )

        .order_by(
            func.count(
                ContinueWatching.id
            ).desc()
        )
        .first()
    )

    top_rated = (
        db.session.query(
            Rating.movie_title,
            func.avg(
                Rating.rating
            ).label(
                "avg_rating"
            )
        )

        .group_by(
            Rating.movie_title
        )

        .order_by(
            func.avg(
                Rating.rating
            ).desc()
        ).first()
    )

    return render_template(
        "admin_dashboard.html",
        movies=all_movies,
        total_users=total_users,
        total_movies=total_movies,
        total_ratings=total_ratings,
        most_watched=most_watched,
        top_rated=top_rated
    )

@app.route("/admin/delete-movie/<int:id>")
def delete_movie(id):
    if "user" not in session:
        return redirect("/login")
    
    user = (
        User.query.filter_by(
            email=session["user"]
        ).first()
    )

    if not user.is_admin:
        flash("Acess Denied","danger")
        return redirect("/")

    movie = (Movie.query.get(id))

    if movie:
        db.session.delete(movie)
        db.session.commit()
        flash(
            "Movie deleted successfully",
            "danger"
        )

    return redirect(
        "/admin/dashboard"
    )

@app.route("/admin/edit-movie/<int:id>",methods=["GET", "POST"])
def edit_movie(id):
    if "user" not in session:
        return redirect("/login")
    
    user = (
        User.query.filter_by(
            email=session["user"]
        ).first()
    )

    if not user.is_admin:
        flash("Acess Denied","danger")
        return redirect("/")
    
    movie = (
        Movie.query.get_or_404(
            id
        )
    )

    if request.method == "POST":
        movie.title = (
            request.form["title"]
        )

        movie.year = int(
            request.form["year"]
        )

        movie.rating = float(
            request.form["rating"]
        )

        movie.genre = (
            request.form["genre"]
        )

        movie.description = (
            request.form["description"]
        )

        movie.trailer = (
            request.form["trailer"]
        )

        poster_file = (
            request.files.get(
                "poster"
            )
        )

        if(poster_file and poster_file.filename):
            filename = (poster_file.filename)
            poster_file.save(
                os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    filename
                )
            )

            movie.poster = (filename)

        db.session.commit()

        flash(
            "Movie updated successfully!",
            "success"
        )

        return redirect(
            "/admin/dashboard"
        )

    return render_template(
        "edit_movie.html",
        movie=movie
    )

if __name__ == "__main__":
    app.run(debug=True)