from flask import Flask, request

app = Flask(__name__)
posts = []

@app.route("/add", methods=["POST"])
def add_post():
    data = request.get_json()
    posts.append(data)
    return {"message": "Post added", "posts": posts}, 201

if __name__ == "__main__":
    app.run(debug=True)
  
