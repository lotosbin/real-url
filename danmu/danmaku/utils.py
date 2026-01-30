from loguru import logger
from pathlib import Path

# logger实例化配置
logs_dir = Path('logs')
if not logs_dir.exists():
    logs_dir.mkdir()
log_file = 'logs/danmu.log'
logger.add(log_file, level='DEBUG', encoding='utf-8',
           rotation="00:00", compression="zip", enqueue=True, colorize=False)
        