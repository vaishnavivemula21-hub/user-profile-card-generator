from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    profile = None
    error = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        role = request.form.get("role", "").strip()
        bio = request.form.get("bio", "").strip()
        image_url = request.form.get("image_url", "").strip()

        if not name or not role or not bio:
            error = "Please fill in your name, role, and bio."
        else:
            profile = {
                "name": name,
                "role": role,
                "bio": bio,
                "image_url": image_url
            }

    return render_template("index.html", profile=profile, error=error)

if __name__ == "__main__":
    app.run(debug=True)
