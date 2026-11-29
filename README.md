# US House Price Prediction

Django web app that predicts a house price from its features (size, rooms, grade, location and so on) with a Gradient Boosting model. Each prediction gets a UUID so it can be looked up later, and the history page charts price trends. `House_Price.ipynb` holds the data analysis and model training on `Housedata.csv`.

Live: https://houseprice.regmicode.com

## Requirements

- Python 3.11 or newer (the server runs 3.11, and `scipy==1.16.1` needs 3.11+)
- No database server: the app uses SQLite

## Local setup

1. Clone and enter the repo:
   ```bash
   git clone https://github.com/Prasiddha9999/US_House_Price_Prediction.git
   cd US_House_Price_Prediction
   ```
2. Create a virtual environment and install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Create your `.env` and fill it in. Set `DJANGO_DEBUG=1` for local development.
   ```bash
   cp .env.example .env
   ```
4. Add the model file. The app loads `predictor/trained_model.pkl`, which is not in git (`*.pkl` is ignored). Copy it from the server, or train the model in `House_Price.ipynb` and save it with `joblib.dump(model, "predictor/trained_model.pkl")`. The notebook does not save the model itself, so add that line. Without the file the pages load but predictions fail.
5. Allow local hosts. `ALLOWED_HOSTS` in `house_price_prediction/settings.py` lists only the production domains, so Django answers `400 Bad Request` on `127.0.0.1`. Add `'127.0.0.1', 'localhost'` to that list on your machine and do not commit the change.
6. Create the database and an admin user:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
7. Run the server:
   ```bash
   python manage.py runserver
   ```
   Open http://127.0.0.1:8000. Past predictions are at `/history/` and the admin at `/admin/`.

## Environment variables

| Name | Required | Purpose |
|---|---|---|
| `DJANGO_SECRET_KEY` | Required | Django secret key. Startup fails without it. |
| `DJANGO_DEBUG` | Optional | `1` turns on debug mode. Any other value, or unset, means off. |

## Deploy

Open a PR into `main`. To release, merge `main` → `production` with a merge commit. GitHub Actions deploys to the cPanel server automatically. Secrets live only in the server's `.env` and are never committed.

## Contributing

Fork the repo, create a branch, and open a PR into `main`. Only the owner merges.

## License

MIT. See [LICENSE](LICENSE).
