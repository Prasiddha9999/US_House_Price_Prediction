import sys
import os

# Full path to your Portfolio directory
project_home = '/home3/regmipra/houseprice.regmicode.com'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'house_price_prediction.settings'  # Replace 'house_price_prediction' if your project folder is named differently

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
