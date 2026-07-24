from flask import Flask, request, render_template
import numpy as np
import joblib

# ---- Load model ----
info = joblib.load("california_info.joblib")
model = info['model']
columns = info['columns']   # e.g. ['MedInc', 'HouseAge', 'AveRooms', ...]

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    error = None
    values = {}

    if request.method == 'POST':
        try:
            Input = []
            for col in columns:
                val = request.form.get(col)
                values[col] = val          # keep what the user typed, to refill the form
                Input.append(float(val))

            arr = np.array(Input).reshape(1, -1)
            output = model.predict(arr)[0]
            prediction = round(float(output) * 100000, 2)   # target is in $100,000 units

        except (TypeError, ValueError):
            error = 'Please fill in all fields with valid numbers.'

    return render_template(
        'index.html',
        columns=columns,
        prediction=prediction,
        error=error,
        values=values
    )


if __name__ == '__main__':
    app.run(debug=True)