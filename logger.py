import logging

logging.basicConfig(
    filename="pipeline.log",
    level=logging.ERROR,
    format="%(asctime)s - %(message)s"
)

try:
    print("Pipeline running")
except Exception as e:
    logging.error(str(e))
