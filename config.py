import os
DB_CONFIG = {
    'host': os.getenv('DB_HOST', '127.0.0.1'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASS', ''),
    'database': os.getenv('DB_NAME', 'moodapp_db'),
    'port': int(os.getenv('DB_PORT', 3306))
}
SECRET_KEY = os.getenv('SECRET_KEY', 'change_this_secret_for_prod')
