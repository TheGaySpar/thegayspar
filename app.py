from flask import Flask, url_for

app = Flask(__name__)

TITLE = "wolf is wolf"


@app.route("/")
def index():
    img = url_for("static", filename="thegayspar.jpg")
    font = url_for("static", filename="fonts/Shrikhand-Regular.ttf")
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{TITLE}</title>
  <style>
    @font-face {{
      font-family: "Shrikhand";
      src: url("{font}") format("truetype");
      font-display: swap;
    }}
    body {{
      margin: 0; padding: 2rem 1rem; background: #FFC5D3; min-height: 100vh;
      box-sizing: border-box; text-align: center; font-family: sans-serif;
    }}

    .rainbow-text {{
      display: inline-block;
      margin: 0 0 2rem;
      padding: 0 0.4em;
      font-family: "Shrikhand", cursive;
      font-size: clamp(3.5rem, 13vw, 9rem);
      font-style: italic;
      font-weight: normal;
      line-height: 1.15;
      background-image: linear-gradient(to right,
        red, orange, yellow, green, blue, indigo, violet, red);
      background-size: 200% auto;
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
      color: transparent;
      animation: rainbow 4s linear infinite;
    }}
    @keyframes rainbow {{
      to {{ background-position: 200% center; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .rainbow-text {{ animation: none; }}
    }}

    img {{ max-width: 100%; max-height: 85vh; height: auto; }}
  </style>
</head>
<body>
  <h1 class="rainbow-text">{TITLE}</h1>
  <br>
  <img src="{img}" alt="">
</body>
</html>
"""


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=1337, debug=True)
