import asyncio
import logging
import random
import sys

from startup_code import check_stock

SLEEP_TIME = 10  # Minutes


async def main(service_name):

    logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)
    logger = logging.getLogger(service_name)

    counter = -1
    while True:
        await check_stock.start(service_name=service_name, logger=logger)
        await asyncio.sleep(random.randint(10, 30))

        await asyncio.sleep(60 * SLEEP_TIME)
        counter += 1


if __name__ == "__main__":
    service_name = str(sys.argv[1])
    asyncio.run(main(service_name))
