"""
If you pass in logging.disable(<level desired>), all subsequeqent log messages of the same priority level or lower will be silenced.
Which is much easier than having to hunt down individual logging code.
"""
import logging
logging.basicConfig(level=logging.INFO, format=' %(asctime)s - %(levelname)s - %(message)s')

logging.critical('Critical error 1. You want to see me.')
logging.disable(logging.ERROR)  # Now anything lower than critical level is disabled.
logging.critical('Critical error 2. You want to see me too.')
logging.error('Error')
logging.warning('Warning')
logging.info('Info')
logging.debug('Debug.')
logging.critical('Critical error 3. And me!!!.')