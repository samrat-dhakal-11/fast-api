from flask import Flask, render_template_string, request

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Multiplication Table</title>
  <style>
    body { margin: 0; padding: 24px; background: #eef3f0; color: #17352c;
           font-family: "Trebuchet MS", Verdana, sans-serif; }
    main { max-width: 360px; margin: 0 auto; }
    form { display: flex; gap: 8px; }
    input { flex: 1; min-width: 0; padding: 10px; font-size: 1.1rem;
            border: 2px solid #17352c; border-radius: 4px; }
    button { padding: 10px 16px; font-size: 1rem; border: 0; border-radius: 4px;
             background: #17352c; color: #fff; cursor: pointer; }
    table { width: 100%; margin-top: 24px; border-collapse: collapse;
            background: #fff; font-size: 1.15rem; }
    td { padding: 8px 12px; border-bottom: 1px solid #cddbd4; }
    td:last-child { text-align: right; font-weight: bold; }
    .error { color: #a32020; }
  </style>
</head>
<body>
  <main>
    <h1>Multiplication table</h1>
    <label for="number">Enter a number</label>
    <form method="post">
      <input id="number" name="number" type="number" step="any"
             value="{{ number }}" required>
      <button type="submit">Show table</button>
    </form>

    {% if error %}<p class="error">{{ error }}</p>{% endif %}

    {% if rows %}
    <table>
      {% for i, result in rows %}
      <tr><td>{{ number }} × {{ i }}</td><td>{{ result }}</td></tr>
      {% endfor %}
    </table>
    {% endif %}
  </main>
</body>
</html>
"""


def clean(value):
    """Show 10.0 as 10 and hide tiny float errors."""
    return int(value) if value.is_integer() else round(value, 10)


@app.route("/", methods=["GET", "POST"])
def home():
    number, rows, error = "", [], ""

    if request.method == "POST":
        number = request.form.get("number", "").strip()
        try:
            n = float(number)
            rows = [(i, clean(n * i)) for i in range(1, 11)]
        except (ValueError, OverflowError):
            error = "Please enter a valid number."

    return render_template_string(PAGE, number=number, rows=rows, error=error)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)