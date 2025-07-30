# US House Price Prediction System

A comprehensive Django web application that predicts house prices using machine learning. Built with Python, Django, PySpark, and scikit-learn, this system provides an intuitive interface for real estate price estimation with unique tracking, historical analysis, and interactive visualizations.

## 🏠 About This Project

This project was developed by **Prasiddha Regmi** as a complete house price prediction solution that integrates machine learning models with a user-friendly web interface. The system allows users to input house characteristics and receive instant price predictions with detailed analysis and trend visualizations.

### Key Features

- 🔮 **Instant Price Predictions**: Fast ML-powered house price estimation
- 🆔 **Unique Tracking System**: Each prediction gets a UUID for easy retrieval
- 📊 **Interactive Charts**: Price trend visualization with Chart.js
- 📱 **Responsive Design**: Mobile-friendly Bootstrap interface
- 🖨️ **Print Support**: Generate printable prediction reports
- 🔍 **Search & History**: Track and search previous predictions
- 👨‍💼 **Admin Panel**: Django admin interface for data management
- 🚀 **RESTful API**: Programmatic access to predictions

## 🛠️ Technology Stack

- **Backend**: Python 3.12, Django 5.2
- **Machine Learning**: scikit-learn, PySpark concepts
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Charts**: Chart.js for data visualization
- **Database**: SQLite (development), PostgreSQL ready
- **Deployment**: Django development server

## 📋 Prerequisites

Before installing this project, make sure you have:

- Python 3.8 or higher
- pip (Python package installer)
- Git
- A modern web browser

## 🚀 Installation Guide

### 1. Clone the Repository

```bash
git clone https://github.com/Prasiddha9999/US_House_Price_Prediction.git
cd US_House_Price_Prediction
```

### 2. Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

```bash
# Create database migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

### 5. Create Admin User (Optional)

```bash
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## 📖 Usage Guide

### Making Predictions

1. **Navigate to Home Page**: Visit `http://127.0.0.1:8000/`
2. **Fill the Form**: Enter house details including:
   - Year built and renovation status
   - Bedrooms, bathrooms, and total rooms
   - Square footage (living, lot, above, basement)
   - Property features (waterfront, view, condition, grade)
   - Location coordinates
3. **Submit**: Click "Predict House Price"
4. **View Results**: Get instant prediction with unique tracking ID

### Viewing History

- **All Predictions**: Visit `/history/` to see recent predictions
- **Search**: Use the search bar to find predictions by ID
- **Details**: Click on any prediction to view full details

### Admin Panel

- **Access**: Visit `/admin/` and login with superuser credentials
- **Manage**: View, edit, and delete prediction records
- **Analytics**: Monitor application usage and data

## 🏗️ Project Structure

```
US_House_Price_Prediction/
├── house_price_prediction/     # Django project settings
│   ├── settings.py            # Configuration
│   ├── urls.py               # Main URL routing
│   └── wsgi.py               # WSGI configuration
├── predictor/                 # Main application
│   ├── models.py             # Database models
│   ├── views.py              # View logic
│   ├── forms.py              # Django forms
│   ├── ml_service.py         # Machine learning service
│   ├── admin.py              # Admin configuration
│   └── urls.py               # App URL routing
├── templates/                 # HTML templates
│   ├── base.html             # Base template
│   └── predictor/            # App-specific templates
├── static/                    # Static files
│   └── css/                  # Stylesheets
├── requirements.txt           # Python dependencies
└── manage.py                 # Django management script
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file for production settings:

```env
DEBUG=False
SECRET_KEY=your-secret-key-here
DATABASE_URL=your-database-url
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

### Database Configuration

For production, update `settings.py` to use PostgreSQL:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 🧪 Testing

Run the test suite:

```bash
python manage.py test
```

## 📊 Machine Learning Model

The system uses a Gradient Boosting Regressor trained on house features:

### Features Used (17 total):
- **Property Basics**: Year, bedrooms, bathrooms, floors
- **Size Metrics**: Living space, lot size, above ground, basement
- **Quality Indicators**: View, condition, grade
- **Location**: Latitude, nearby living space, lot size
- **Special Features**: Waterfront access, renovation status

### Model Performance:
- **Algorithm**: Gradient Boosting Regressor
- **Training**: Synthetic demo data for fast predictions
- **Accuracy**: Optimized for realistic price estimation
- **Speed**: Sub-second prediction time

## 🚀 Deployment

### Production Deployment

1. **Collect Static Files**:
```bash
python manage.py collectstatic
```

2. **Use Production Server**:
```bash
pip install gunicorn
gunicorn house_price_prediction.wsgi:application
```

3. **Configure Web Server**: Set up Nginx or Apache as reverse proxy

### Docker Deployment

```dockerfile
FROM python:3.12
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Developer

**Prasiddha Regmi**
- GitHub: [@Prasiddha9999](https://github.com/Prasiddha9999)
- Project: [US House Price Prediction](https://github.com/Prasiddha9999/US_House_Price_Prediction)

## 🙏 Acknowledgments

- Django framework for robust web development
- scikit-learn for machine learning capabilities
- Bootstrap for responsive UI components
- Chart.js for interactive data visualization
- The open-source community for inspiration and tools

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/Prasiddha9999/US_House_Price_Prediction/issues) page
2. Create a new issue with detailed description
3. Contact the developer through GitHub

---

**Built with ❤️ using Python, Django, PySpark, and Machine Learning**
