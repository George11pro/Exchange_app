import datetime
import os
import traceback

LOG_FILE = "logs/app.log"
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

class Logger:
    LEVELS = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL", "EXCEPTION", "TRACEBACK"]

    def __init__(self, to_file=True, level="INFO"):
        self.to_file = to_file
        self.level = level

    def _log(self, message: str, level: str = "INFO"):
        # Пропускаем сообщения ниже установленного уровня
        if self.LEVELS.index(level) < self.LEVELS.index(self.level):
            return

        timestamp = datetime.datetime.now().isoformat()
        log_message = f"[{timestamp}] [{level}] {message}"

        print(log_message)

        if self.to_file:
            try:
                with open(LOG_FILE, "a", encoding="utf-8") as f:
                    f.write(log_message + "\n")
            except Exception as e:
                print(f"[Logger Error] Failed to write log to file: {e}")

    def debug(self, message: str):
        self._log(message, "DEBUG")

    def info(self, message: str):
        self._log(message, "INFO")

    def warning(self, message: str):
        self._log(message, "WARNING")

    def error(self, message: str):
        self._log(message, "ERROR")

    def critical(self, message: str):
        self._log(message, "CRITICAL")

    def exception(self, message: str):
        self._log(message, "EXCEPTION")
        self._log(traceback.format_exc(), "TRACEBACK")

# Глобальный экземпляр логгера для удобства импорта
logger = Logger(level="INFO")
