# 🛒 PriceCheck

PriceCheck is a **market price comparison web app** built with Django.  
It allows users to **search for products** and see details like category, price, unit, trader, and location.  
The goal is to promote **price transparency** and help people make smarter buying decisions in local markets.
The backend was done by me but the frontend was done by a friend of mine Adeolu.

---

## ✨ Features
- 🔍 **Search products** by name.
- 📊 **View results in a table** with price, unit, category, trader, and location.
- 🗂 **Predefined categories** (no need for users to create them).
- ✅ Admin panel for managing categories, products, and traders.
- 📅 Timestamps on product listings to know how recent the info is.

---

## 📖 Story Behind PriceCheck
In many Nigerian markets, prices of goods vary wildly.  
One trader might sell rice at ₦50,000 while another sells at ₦55,000 — and buyers have no way of knowing the true fair price.  

**PriceCheck** solves this by creating a **centralized app** where anyone can quickly check the latest prices of products, saving time and promoting transparency.

---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/pricecheck.git
   cd pricecheck

2. Create a virtual environment
    python -m venv venv
    source venv/bin/activate   # On macOS/Linux
    venv\Scripts\activate      # On Windows

3. Install dependencies
    pip install -r requirements.txt

4. Apply migrations
    python manage.py makemigrations
    python manage.py migrate

5. Create a superuser
    python manage.py createsuperuser

6. Run the development server
    python manage.py runserver

7. Open the app in your browser:
    http://127.0.0.1:8000/


## 📂 Project Structure
pricecheck/
│── market/        # App for categories, products, search
│── users/         # Custom user model, login/signup
│── templates/     # HTML templates
│── static/        # CSS, JS, images
│── pricecheck/    # Project settings & URLs
│── manage.py

## 🔮 Future Improvements
- 📱 Mobile app version (Kivy/React Native).
- 📊 Dashboard for analyzing price trends.
- 👥 Crowdsourcing product price updates from multiple traders.


## License
This project is licensed for educational and personal use. You may fork or modify it freely for learning purposes.

---
Made by Iyendo Daniel Okeoghene