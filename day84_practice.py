from flask import Flask, render_template

# 1. Create the application instance (added the missing '=')
app = Flask(__name__)



# 2. Define a URL path and attach it to a Python function
@app.route("/")
def home():
  
  
# 3. Load and return an HTML file from your 'templates' folder
    return render_template("index.html")


# 4. Run the local development server
if __name__ == "__main__":
  app.run(debug=True)
  
