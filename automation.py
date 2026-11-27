
import time
import logging
from monitor import get_system_health

logging.basicConfig(
    filename="system_v2.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

while True:
    try:
        health = get_system_health()

        logging.info(f"System Health: {health}")

        if health["cpu"] >= 80:
            logging.warning("High CPU usage detected!")

        if health["memory"] >= 80:
            logging.warning("High memory usage detected!")

        if health["disk"] >= 80:
            logging.warning("High disk usage detected!")

    except Exception as e:
        logging.error(f"Monitoring failed: {e}")

    time.sleep(10)
