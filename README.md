# California House Price Predictor

A Flask web application that predicts median house values in California using a Linear Regression model trained on the California Housing dataset. Users enter housing/demographic features through a web form and get an instant price prediction.

## 🚀 Features

- Clean, modern glassmorphism-style UI (pure HTML/CSS, no JavaScript)
- Form fields generated automatically from the model's feature list
- Server-side prediction using a pre-trained scikit-learn Linear Regression model
- Input validation with friendly error messages

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **ML:** scikit-learn (Linear Regression), pandas, NumPy, joblib
- **Frontend:** HTML, CSS (Jinja2 templating)

## 📸 Screenshot

![App Screenshot](screenshot.png)

## 📁 Project Structure

```
house_price_app/
│
├── app.py                    # Flask backend
├── requirements.txt          # Python dependencies
├── california_info.joblib    # Trained model + feature columns
├── screenshot.png            # App screenshot
│
├── templates/
│   └── index.html            # Web page (form + result)
│
└── static/
    └── style.css              # Styling
```

## ⚙️ Setup & Installation

1. **Clone the repository**
   ```
   git clone https://github.com/ramyamaicharla/house-price-predictor.git
   cd house-price-predictor
   ```

2. **Create and activate a virtual environment**
   ```
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS/Linux
   ```

3. **Install dependencies**
   ```
   pip install -r requirements.txt
   ```

4. **Run the app**
   ```
   python app.py
   ```

5. Open your browser at:
   ```
   http://127.0.0.1:5000/
   ```

## 📊 Model

The model is a **Linear Regression** model trained on the California Housing dataset, predicting `MedHouseVal` (median house value) based on features such as median income, house age, average rooms, population, and location (latitude/longitude).

## 🙋 Author

**Ramya Maicharla**
- GitHub: [github.com/ramyamaicharla](https://github.com/ramyamaicharla)
- LinkedIn: [linkedin.com/in/maicharlaramya](https://linkedin.com/in/maicharlaramya)