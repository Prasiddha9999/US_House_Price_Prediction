# Troubleshooting Guide

This guide helps you resolve common issues when setting up and running the US House Price Prediction application.

## 🔧 Common Installation Issues

### 1. Python Version Issues

**Problem**: `python: command not found` or version conflicts

**Solution**:
```bash
# Check Python version
python --version
# or
python3 --version

# If Python 3.8+ is not installed, download from python.org
# On Windows, make sure Python is added to PATH
```

### 2. Virtual Environment Issues

**Problem**: Virtual environment not activating

**Solution**:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Verify activation (should show (venv) in prompt)
```

### 3. Package Installation Failures

**Problem**: `pip install` fails or packages not found

**Solution**:
```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Install packages one by one if requirements.txt fails
pip install Django==5.2
pip install pandas==2.3.1
pip install numpy==1.26.4
pip install scikit-learn==1.7.1

# For Windows users with compilation issues
pip install --only-binary=all -r requirements.txt
```

## 🗄️ Database Issues

### 1. Migration Errors

**Problem**: `django.db.utils.OperationalError` or migration conflicts

**Solution**:
```bash
# Delete existing migrations (if safe to do so)
rm predictor/migrations/0001_initial.py

# Create fresh migrations
python manage.py makemigrations predictor
python manage.py migrate

# If database is corrupted, delete and recreate
rm db.sqlite3
python manage.py migrate
```

### 2. Admin User Creation Issues

**Problem**: Cannot create superuser or login to admin

**Solution**:
```bash
# Create superuser interactively
python manage.py createsuperuser

# Or create programmatically
python manage.py shell
>>> from django.contrib.auth import get_user_model
>>> User = get_user_model()
>>> User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
>>> exit()
```

## 🌐 Server Issues

### 1. Port Already in Use

**Problem**: `Error: That port is already in use`

**Solution**:
```bash
# Use different port
python manage.py runserver 8001

# Or find and kill process using port 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F

# macOS/Linux:
lsof -ti:8000 | xargs kill -9
```

### 2. Static Files Not Loading

**Problem**: CSS/JS files not loading, styling broken

**Solution**:
```bash
# Collect static files
python manage.py collectstatic

# Check settings.py has correct static configuration
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

# For development, ensure DEBUG = True
```

## 🤖 Machine Learning Issues

### 1. Model Training Errors

**Problem**: ML model fails to train or predict

**Solution**:
```bash
# Check if model directory exists
mkdir -p models

# Verify scikit-learn installation
python -c "import sklearn; print(sklearn.__version__)"

# If model file is corrupted, delete and retrain
rm models/house_price_model.pkl
# Restart server to trigger model recreation
```

### 2. Prediction Timeout

**Problem**: Predictions take too long or timeout

**Solution**:
- The app uses a lightweight demo model for fast predictions
- If still slow, check system resources
- Reduce model complexity in `ml_service.py` if needed

## 🎨 Frontend Issues

### 1. Bootstrap Not Loading

**Problem**: Page looks unstyled, Bootstrap CSS not loading

**Solution**:
- Check internet connection (Bootstrap loads from CDN)
- Verify CDN links in `templates/base.html`
- For offline use, download Bootstrap locally

### 2. Charts Not Displaying

**Problem**: Chart.js visualizations not showing

**Solution**:
```javascript
// Check browser console for errors
// Verify Chart.js CDN in base.html
// Ensure canvas element exists in template
```

## 🔐 Security Issues

### 1. CSRF Token Errors

**Problem**: `CSRF verification failed`

**Solution**:
```html
<!-- Ensure forms include CSRF token -->
{% csrf_token %}

<!-- Check CSRF middleware in settings.py -->
MIDDLEWARE = [
    'django.middleware.csrf.CsrfViewMiddleware',
    ...
]
```

### 2. Allowed Hosts Error

**Problem**: `DisallowedHost` error in production

**Solution**:
```python
# In settings.py
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com', 'localhost', '127.0.0.1']
```

## 📱 Browser Compatibility

### Supported Browsers
- Chrome 80+
- Firefox 75+
- Safari 13+
- Edge 80+

### Common Browser Issues
- **IE/Old browsers**: Not supported, upgrade browser
- **Mobile Safari**: Some Chart.js features may be limited
- **Ad blockers**: May block CDN resources

## 🚀 Performance Optimization

### 1. Slow Page Loading

**Solutions**:
```python
# Enable caching in settings.py
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
    }
}

# Optimize database queries
# Use select_related() and prefetch_related()
```

### 2. Memory Issues

**Solutions**:
- Reduce model complexity
- Implement pagination for history page
- Clear old prediction records periodically

## 📞 Getting Help

If you're still experiencing issues:

1. **Check the logs**: Look for error messages in terminal
2. **Enable DEBUG**: Set `DEBUG = True` in settings.py for detailed errors
3. **GitHub Issues**: Create an issue at the repository
4. **Documentation**: Review Django and scikit-learn documentation

## 🔍 Debug Mode

Enable detailed error reporting:

```python
# In settings.py
DEBUG = True
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['console'],
            'level': 'INFO',
        },
    },
}
```

## ✅ Health Check

Verify your installation:

```bash
# Check Python and Django
python --version
python -c "import django; print(django.get_version())"

# Check database
python manage.py check

# Check static files
python manage.py findstatic css/style.css

# Test prediction API
curl -X GET http://127.0.0.1:8000/api/predict/
```

---

**Need more help?** Contact the developer or create an issue on GitHub!
