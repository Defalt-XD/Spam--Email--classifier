# Django JWT Project

This project is a Django application with JWT authentication and a custom app (`myapp`).

## Features
- JWT authentication
- Custom user features
- Machine learning model integration (`model.joblib`)
- Feature extraction (`extract_features.py`)
- Admin dashboard (`dashboard.html`)

## Setup
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run migrations:
   ```bash
   python manage.py migrate
   ```
4. Start the server:
   ```bash
   python manage.py runserver
   ```

## Folder Structure
- `jwtauth/` - Django project settings
- `myapp/` - Main app with ML integration
- `templates/myapp/` - HTML templates

## Notes
- The ML model is stored in `myapp/model.joblib`.
- Feature extraction logic is in `myapp/extract_features.py`.
- Dashboard is available at `/dashboard/`.

## License
MIT
