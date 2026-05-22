import logging

# Создаем логгер
logger = logging.getLogger('medical_app')
logger.setLevel(logging.DEBUG)  # Уровень логирования: DEBUG, INFO, WARNING, ERROR, CRITICAL

# Создаем обработчик для вывода логов в консоль
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)

# Создаем форматтер и добавляем его обработчику
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
console_handler.setFormatter(formatter)

# Добавляем обработчик к логгеру
logger.addHandler(console_handler)

# Пример использования:
# logger.debug("Это отладочное сообщение")
# logger.info("Информационное сообщение")
# logger.warning("Предупреждение")
# logger.error("Ошибка")
# logger.critical("Критическая ошибка")
from logger import logger

logger.info("Запуск системы")
logger.error("Произошла ошибка при обработке данных")