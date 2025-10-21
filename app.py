from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

notes = []
posts = []

@app.route("/")
def home():
    return render_template("index.html", notes=notes)

@app.route("/add_note", methods=["GET", "POST"])
def add_note():
    if request.method == "POST":
        note = request.form['note']
        if note:
            notes.append(note)
            return redirect(url_for('home'))
    return render_template("add_note.html")


@app.route("/delete/<int:index>")
def delete(index):
    if 0 <= index < len(notes):
        notes.pop(index)

    return redirect(url_for('home'))


@app.route("/add_post", methods=["GET", "POST"])
def add_post():
    if request.method == "POST":
        id = request.form['id']
        title = request.form['title']
        content = request.form['content']

        if title and content:
            post_details = {
                 "id": id,
                "title": title,
                "content": content
            }
            posts.append(post_details)
            return redirect(url_for('list_posts'))
    return render_template("add_post.html")

@app.get("posts")
def list_posts():
    return render_template("posts.html", posts)