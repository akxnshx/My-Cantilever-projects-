import os
import pandas as pd
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    # Always use absolute path
    file_path = os.path.abspath("books.xlsx")
    print("Trying to read:", file_path)

    # Read the Excel file
    df = pd.read_excel(file_path)
    books = df.to_dict(orient='records')

    return render_template("index.html", books=books)

if __name__ == "__main__":
    app.run(port=5000, debug=True)
