
![Image Colour Extr..png](Image%20Colour%20Extr..png)

# Image Colour Extractor 🎨

A web application that allows users to upload an image and extract its **10 most common colours**, displaying each colour as a swatch alongside its HEX code.

Built with Python, Flask, NumPy, Pillow, HTML, CSS, and JavaScript.

## Features

- Upload images directly from your device.
- Extract the 10 most frequently occurring colours.
- Display extracted colours as visual swatches.
- Show HEX codes when hovering over colour swatches.
- Click a colour swatch to copy its HEX code.
- Responsive layout for different screen sizes.

## Technologies Used

- **Python** – Application logic.
- **Flask** – Web framework.
- **NumPy** – Image pixel analysis and colour frequency counting.
- **Pillow** – Image loading and conversion.
- **HTML** – Page structure.
- **CSS** – Styling and responsive layout.
- **JavaScript** – Clipboard functionality.

## How It Works

1. The user uploads an image.
2. Pillow opens the image and converts it to RGB format.
3. NumPy converts the image into an array of pixel values.
4. The pixel data is analysed to identify unique colours and count their occurrences.
5. The 10 most common colours are selected.
6. Their RGB values are converted into HEX codes.
7. Flask passes the results to the HTML template for display.

## Installation

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
```

**2. Navigate into the project folder**

```bash
cd Image-Colour-Extractor
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

Windows:

```bash
.venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
python main.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## DEMON LINK
https://youtu.be/fXT2Z0EkGmg


## Project Structure

```text
Image-Colour-Extractor/
│
├── main.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    │   └── styles.css
    ├── js/
    │   └── script.js
    └── uploads/
```

## What I Learned

- How to handle image uploads in Flask.
- How Pillow loads and converts images.
- How images are represented as NumPy arrays.
- How to use NumPy to count unique pixel values.
- How to sort data and extract the most frequent colours.
- How to convert RGB values into HEX colour codes.
- How to connect JavaScript clipboard functionality to HTML elements.

## Future Improvements

- Add support for downloading extracted colour palettes.
- Display the percentage or frequency of each extracted colour.
- Improve image validation and error handling.

---

**Author:** Joseph Eneji