import time
import logging
from config import settings
from fetcher import get_public_ip
from reporter import get_reporters

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def main():
    logger.info(f"Starting Public IP Reporter (Interval: {settings.CHECK_INTERVAL}s)")
    reporters = get_reporters()

    last_reported_ip = None

    while True:
        try:
            current_ip = get_public_ip()

            if current_ip:
                if current_ip != last_reported_ip:
                    logger.info(f"Detected IP: {current_ip}")

                    for reporter in reporters:
                        reporter.report(current_ip)

                    last_reported_ip = current_ip
                else:
                    logger.debug(f"IP unchanged: {current_ip}")
            else:
                logger.warning("Could not detect public IP.")

        except Exception as e:
            logger.error(f"An unexpected error occurred in the main loop: {e}")

        time.sleep(settings.CHECK_INTERVAL)

if __name__ == "__main__":
    main()
