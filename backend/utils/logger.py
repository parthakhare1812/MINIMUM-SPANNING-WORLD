import logging
import sys


class SimulationLogger:

    def __init__(self):

        self.logger = logging.getLogger(
            "MinimumSpanningWorld"
        )

        self.logger.setLevel(logging.INFO)

        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] %(message)s"
        )

        console_handler = logging.StreamHandler(
            sys.stdout
        )

        console_handler.setFormatter(
            formatter
        )

        if not self.logger.handlers:

            self.logger.addHandler(
                console_handler
            )

    def info(self, message):

        self.logger.info(message)

    def warning(self, message):

        self.logger.warning(message)

    def error(self, message):

        self.logger.error(message)

    def critical(self, message):

        self.logger.critical(message)


logger = SimulationLogger()