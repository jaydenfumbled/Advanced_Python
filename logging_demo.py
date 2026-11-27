"""
Assignment 14: Various uses of the logging module

    1. Basic logging and the five log levels
    2. Custom message format
    3. Logging to the console and a file at the same time (different levels)
    4. Logging exceptions with the full traceback
    5. Logger hierarchy (parent and child loggers)
    6. Filters (hide messages that contain a password)
    7. RotatingFileHandler (start a new log file when one gets too big)
    8. Configuring logging from a dictionary (dictConfig)
    9. Adding extra information to log records

Log files are written to the logs/ folder next to this script.
"""

import logging
import logging.config
import logging.handlers
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)


def heading(text):
    print("\n" + "=" * 60 + f"\n{text}\n" + "=" * 60)


def make_logger(name, level=logging.DEBUG, fmt="%(levelname)-8s %(message)s"):
    """Helper: a logger with its own console handler that does not pass messages up."""
    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.handlers.clear()
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter(fmt))
    logger.addHandler(handler)
    logger.propagate = False
    return logger


# ---------------------------------------------------------------- 1
def demo_levels():
    heading("1. Log levels: DEBUG < INFO < WARNING < ERROR < CRITICAL")
    logger = make_logger("levels")

    logger.debug("Detailed information for diagnosing problems")
    logger.info("The program is working as expected")
    logger.warning("Something unexpected happened, but the program still works")
    logger.error("A function could not do its job")
    logger.critical("A serious error - the program may not be able to continue")

    print("\nNow the level is set to WARNING, so DEBUG and INFO are ignored:")
    logger.setLevel(logging.WARNING)
    logger.debug("You will NOT see this")
    logger.info("You will NOT see this either")
    logger.warning("Only WARNING and above are shown")
    logger.error("Errors are still shown")


# ---------------------------------------------------------------- 2
def demo_format():
    heading("2. Custom format: time, logger name, level, function and line number")
    fmt = "%(asctime)s | %(name)s | %(levelname)s | %(funcName)s():%(lineno)d | %(message)s"
    logger = make_logger("formatter", fmt=fmt)
    logger.info("User logged in")
    logger.warning("Disk space below 10 percent")


# ---------------------------------------------------------------- 3
def demo_file_and_console():
    heading("3. Console shows WARNING+, file app.log stores everything")
    logger = logging.getLogger("app_file")
    logger.setLevel(logging.DEBUG)
    logger.handlers.clear()
    logger.propagate = False

    console = logging.StreamHandler()
    console.setLevel(logging.WARNING)
    console.setFormatter(logging.Formatter("CONSOLE: %(levelname)s - %(message)s"))

    log_path = os.path.join(LOG_DIR, "app.log")
    file_handler = logging.FileHandler(log_path, mode="w")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))

    logger.addHandler(console)
    logger.addHandler(file_handler)

    logger.debug("Connecting to the database")
    logger.info("Connected successfully")
    logger.warning("Query took 3.2 seconds")
    logger.error("Could not save the record")

    file_handler.close()
    print("\nContents of logs/app.log:")
    with open(log_path) as f:
        print(f.read().rstrip())


# ---------------------------------------------------------------- 4
def demo_exceptions():
    heading("4. Logging an exception with its traceback")
    logger = make_logger("errors")
    try:
        marks = [80, 90, 70]
        average = sum(marks) / 0
    except ZeroDivisionError:
        logger.exception("Failed to calculate the average")   # level ERROR + traceback
    logger.info("The program keeps running after the error")


# ---------------------------------------------------------------- 5
def demo_hierarchy():
    heading("5. Logger hierarchy: 'shop' is the parent of 'shop.orders' and 'shop.payments'")
    parent = make_logger("shop", fmt="%(name)-14s %(levelname)-8s %(message)s")
    orders = logging.getLogger("shop.orders")         # no handler of its own
    payments = logging.getLogger("shop.payments")

    orders.info("Order #101 placed")                  # passed up to the 'shop' handler
    payments.warning("Payment for order #101 is pending")
    parent.info("Shop is open")
    print(f"Parent of 'shop.orders' is: '{orders.parent.name}'")


# ---------------------------------------------------------------- 6
class HidePasswordFilter(logging.Filter):
    """Blocks any log message that contains the word 'password'."""

    def filter(self, record):
        return "password" not in record.getMessage().lower()


def demo_filter():
    heading("6. Filters: messages containing 'password' are blocked")
    logger = make_logger("secure")
    logger.addFilter(HidePasswordFilter())
    logger.info("User rahul logged in")
    logger.info("User typed password=abc123")      # blocked
    logger.info("User opened the dashboard")


# ---------------------------------------------------------------- 7
def demo_rotating():
    heading("7. RotatingFileHandler: max 300 bytes per file, keep 3 backups")
    for old in os.listdir(LOG_DIR):
        if old.startswith("rotating.log"):
            os.remove(os.path.join(LOG_DIR, old))

    logger = logging.getLogger("rotating")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    logger.propagate = False
    handler = logging.handlers.RotatingFileHandler(
        os.path.join(LOG_DIR, "rotating.log"), maxBytes=300, backupCount=3)
    handler.setFormatter(logging.Formatter("%(asctime)s %(message)s"))
    logger.addHandler(handler)

    for i in range(1, 21):
        logger.info(f"Sensor reading number {i}")
    handler.close()

    files = sorted(f for f in os.listdir(LOG_DIR) if f.startswith("rotating.log"))
    print("Files created:", files)


# ---------------------------------------------------------------- 8
def demo_dict_config():
    heading("8. Configuring logging with dictConfig")
    config = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "simple": {"format": "[%(levelname)s] %(name)s: %(message)s"},
        },
        "handlers": {
            "console": {"class": "logging.StreamHandler", "formatter": "simple",
                        "level": "INFO"},
        },
        "loggers": {
            "configured_app": {"handlers": ["console"], "level": "INFO",
                               "propagate": False},
        },
    }
    logging.config.dictConfig(config)
    logger = logging.getLogger("configured_app")
    logger.debug("Hidden: level is INFO")
    logger.info("Logger set up from a dictionary")
    logger.error("Errors use the same format")


# ---------------------------------------------------------------- 9
def demo_extra():
    heading("9. Adding extra fields (user, ip) to each message")
    logger = make_logger("audit",
                         fmt="%(levelname)s user=%(user)s ip=%(ip)s -> %(message)s")
    logger.info("Opened report", extra={"user": "priya", "ip": "10.0.0.5"})
    logger.warning("Too many login attempts", extra={"user": "rahul", "ip": "10.0.0.9"})


if __name__ == "__main__":
    demo_levels()
    demo_format()
    demo_file_and_console()
    demo_exceptions()
    demo_hierarchy()
    demo_filter()
    demo_rotating()
    demo_dict_config()
    demo_extra()
