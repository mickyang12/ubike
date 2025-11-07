#!/usr/bin/env python3
"""
UBike Scraper - Main Script
Fixed import to use ubike_config instead of config to avoid naming conflicts
"""

import requests
import pymysql
import json
import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime
from typing import Dict, List, Optional, Tuple

# Fixed import - use ubike_config instead of config
from ubike_config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG

# Configure logging
def setup_logging():
    """Setup logging configuration"""
    logger = logging.getLogger('ubike_scraper')
    logger.setLevel(getattr(logging, LOG_CONFIG['log_level']))

    # Create rotating file handler
    handler = RotatingFileHandler(
        LOG_CONFIG['log_file'],
        maxBytes=LOG_CONFIG['log_max_bytes'],
        backupCount=LOG_CONFIG['log_backup_count']
    )

    # Create formatter
    formatter = logging.Formatter(LOG_CONFIG['log_format'])
    handler.setFormatter(formatter)

    # Add handler to logger
    logger.addHandler(handler)

    # Also log to console
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    return logger

logger = setup_logging()


class UBikeScraper:
    """UBike data scraper"""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': SCRAPER_CONFIG['user_agent']})
        self.db_connection = None

    def connect_db(self):
        """Connect to database"""
        try:
            self.db_connection = pymysql.connect(**DB_CONFIG)
            logger.info("Database connection established")
        except Exception as e:
            logger.error(f"Failed to connect to database: {e}")
            raise

    def fetch_data(self, city: str) -> Optional[List[Dict]]:
        """Fetch UBike data for a specific city"""
        if city not in URL_TEMPLATES:
            logger.error(f"Unknown city: {city}")
            return None

        url = URL_TEMPLATES[city]

        for attempt in range(SCRAPER_CONFIG['retry_times']):
            try:
                logger.info(f"Fetching data from {city} (attempt {attempt + 1})")
                response = self.session.get(
                    url,
                    timeout=SCRAPER_CONFIG['timeout']
                )
                response.raise_for_status()

                data = response.json()
                logger.info(f"Successfully fetched {len(data)} records from {city}")
                return data

            except Exception as e:
                logger.warning(f"Attempt {attempt + 1} failed: {e}")
                if attempt < SCRAPER_CONFIG['retry_times'] - 1:
                    import time
                    time.sleep(SCRAPER_CONFIG['retry_delay'])
                else:
                    logger.error(f"All retry attempts failed for {city}")
                    return None

    def save_to_db(self, data: List[Dict], city: str):
        """Save data to database"""
        if not self.db_connection:
            self.connect_db()

        try:
            with self.db_connection.cursor() as cursor:
                # Example insert - adjust based on your schema
                sql = """
                    INSERT INTO ubike_stations
                    (city, station_id, station_name, available_bikes,
                     available_spaces, update_time)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    ON DUPLICATE KEY UPDATE
                    available_bikes = VALUES(available_bikes),
                    available_spaces = VALUES(available_spaces),
                    update_time = VALUES(update_time)
                """

                for record in data:
                    # Adjust field names based on actual API response
                    cursor.execute(sql, (
                        city,
                        record.get('sno'),
                        record.get('sna'),
                        record.get('available_rent_bikes'),
                        record.get('available_return_bikes'),
                        datetime.now()
                    ))

            self.db_connection.commit()
            logger.info(f"Saved {len(data)} records to database")

        except Exception as e:
            logger.error(f"Failed to save data: {e}")
            self.db_connection.rollback()
            raise

    def run(self):
        """Main execution"""
        logger.info("UBike scraper started")

        for city in URL_TEMPLATES.keys():
            data = self.fetch_data(city)
            if data:
                self.save_to_db(data, city)

        logger.info("UBike scraper completed")

    def close(self):
        """Clean up resources"""
        if self.db_connection:
            self.db_connection.close()
            logger.info("Database connection closed")


if __name__ == '__main__':
    scraper = UBikeScraper()
    try:
        scraper.run()
    finally:
        scraper.close()
