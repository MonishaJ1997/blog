from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config["SECRET_KEY"] = "secret123"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///blog.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# Model
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    author = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

with app.app_context():
    db.create_all()

# List all posts
@app.route("/")
def index():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template("index.html", posts=posts)

# Add new post via GET
@app.route("/add")
def add():
    title = request.args.get("title")
    content = request.args.get("content")
    author = request.args.get("author")

    if title and content and author:
        new_post = Post(title=title, content=content, author=author)
        db.session.add(new_post)
        db.session.commit()
        flash("Post created successfully!", "success")
        return redirect(url_for("index"))

    return render_template("add.html")

# Edit post
@app.route("/edit/<int:id>", methods=["GET"])
def edit(id):
    post = Post.query.get_or_404(id)
    title = request.args.get("title")
    content = request.args.get("content")
    author = request.args.get("author")

    if title and content and author:
        post.title = title
        post.content = content
        post.author = author
        db.session.commit()
        flash("Post updated successfully!", "success")
        return redirect(url_for("index"))

    return render_template("edit.html", post=post)

# Delete post
@app.route("/delete/<int:id>")
def delete(id):
    post = Post.query.get_or_404(id)
    db.session.delete(post)
    db.session.commit()
    flash("Post deleted successfully!", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
