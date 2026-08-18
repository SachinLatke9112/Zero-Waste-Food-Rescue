# Zero Waste Food Management System

A comprehensive web application built with Flask designed to connect food donors with those in need. The goal of this project is to reduce food waste by providing a platform where excess food can be easily listed, discovered, and claimed by individuals or organizations.

## 🚀 Features

- **User Authentication**: Secure sign-up and login using `Flask-Login` and `Flask-Bcrypt`.
- **Role-based Access**: Different roles for Donors, Receivers, and Admins.
- **Food Donation Management**: Donors can easily list available food, including details, location, and expiry time.
- **Automated Expiry Tracking**: The system automatically monitors food expiry dates and updates their availability status.
- **Food Requests**: Receivers can browse available food items and submit requests.
- **Rating System**: Users can rate their experiences to build trust within the community.

## 🛠️ Tech Stack

- **Backend**: Python 3, Flask
- **Database**: SQLite (managed with SQLAlchemy ORM)
- **Authentication**: Flask-Login, Flask-Bcrypt
- **Frontend**: HTML5, CSS3, Jinja2 Templates
- **Forms**: Flask-WTF

## ⚙️ Installation & Setup

Follow these steps to run the project locally on your machine:

1. **Clone the repository**
   ```bash
   git clone https://github.com/SachinLatke9112/Zero_Waste_Food_Management_System.git
   cd Zero_Waste_Food_Management_System
   ```

2. **Create a Virtual Environment (Optional but recommended)**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**
   - Create a `.env` file in the root directory (if not present) and configure your secret keys and database URI if needed.

5. **Run the Application**
   ```bash
   python app.py
   ```
   The application should now be running on `http://127.0.0.1:5000/`.

## 📂 Project Structure

- `app.py`: The main entry point of the application containing the routing and core logic.
- `config.py`: Configuration settings for the Flask app.
- `forms.py`: WTForms definitions for user input (Registration, Login, Adding Food).
- `models.py`: (if applicable) Database schema definitions.
- `templates/`: HTML files (Jinja2 templates) for the frontend views.
- `static/`: Static assets like CSS, JavaScript, and images.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! 
Feel free to check [issues page](https://github.com/SachinLatke9112/Zero_Waste_Food_Management_System/issues).

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
