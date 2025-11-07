"""
UBike Scraper Configuration
Renamed from 'config.py' to 'ubike_config.py' to avoid conflicts with system-installed config packages
"""

# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'your_username',
    'password': 'your_password',
    'database': 'ubike_db',
    'charset': 'utf8mb4'
}

# URL Templates for scraping
URL_TEMPLATES = {
    'taipei': 'https://tcgbusfs.blob.core.windows.net/dotapp/youbike/v2/youbike_immediate.json',
    'newtaipei': 'https://data.ntpc.gov.tw/api/datasets/71CD1490-A2DF-4198-BEF1-318479775E8A/json',
    # Add more city URLs as needed
}

# Scraper Configuration
SCRAPER_CONFIG = {
    'timeout': 30,  # Request timeout in seconds
    'retry_times': 3,  # Number of retries on failure
    'retry_delay': 5,  # Delay between retries in seconds
    'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

# Logging Configuration
LOG_CONFIG = {
    'log_level': 'INFO',
    'log_file': 'ubike_scraper.log',
    'log_format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'log_max_bytes': 10 * 1024 * 1024,  # 10MB
    'log_backup_count': 5
}
