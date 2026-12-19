from flask import Flask, render_template, request
import numpy as np
from PIL import Image  #Image module from Pillow is responsible for opening and manipulating image files.
import os


app = Flask(__name__)

UPLOADED_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOADED_FOLDER
os.makedirs(UPLOADED_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def home():
    hex_colours = []
    if request.method == "POST":
        uploaded_file = request.files["image"]
        uploaded_file.save(
            os.path.join(app.config["UPLOAD_FOLDER"], uploaded_file.filename)
        )
        image = Image.open(uploaded_file).convert("RGB")
        image_array = np.array(image) #converts the image into a NumPy array.
        pixels = image_array.reshape(-1, 3)
        unique_colours, counts = np.unique(
            pixels,
            axis = 0,
            return_counts=True,
        ) #axis=0: It tells NumPy to compare complete rows rather than individual numbers
        #return_counts = True: It tells NumPy to return the frequency of each unique row
        top_indices = np.argsort(counts)[::-1][:10]
        top_colours = unique_colours[top_indices]

        # Converting RGB values into HEX codes
        for r, g, b in top_colours:
            hex_colour = f"#{r:02X}{g:02X}{b:02X}"
            hex_colours.append(hex_colour)



    return render_template("index.html", hex_colours=hex_colours)

















if __name__ == "__main__":
    app.run(debug=True)
