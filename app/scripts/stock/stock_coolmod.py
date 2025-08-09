import re
import time
import random
import asyncio
import aiohttp
import lxml.html

import app.scripts.stock.database_functions as database_functions

import app.scripts.common.functions as functions
import app.scripts.common.inputs as auxiliary_inputs
import app.scripts.common.requests_handler as requests_handler
import app.scripts.common.error_messages as error
import app.scripts.common.valid_messages as valid
from app.scripts.common.functions import parse_number

SHOP = "Coolmod"
WEB = "https://www.coolmod.com"
IMAGES_FOLDER = "/usr/src/app/images/coolmod"

HEADERS = {
    "Host": "www.coolmod.com",
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:103.0) Gecko/20100101 Firefox/103.0",
    "Accept": "*/*",
    "Accept-Language": "es-ES,es;q=0.8",
    "Accept-Encoding": "gzip, deflate, br",
    "Referer": "https://www.coolmod.com/",
    "Origin": "https://www.coolmod.com",
    "DNT": "1",
    "Connection": "keep-alive",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "cross-site",
    "Sec-GPC": "1",
    "Pragma": "no-cache",
    "Cache-Control": "no-cache",
}

amd_pattern     = re.compile(r'RX\s*90[6-9]0')
nvidia_pattern  = re.compile(r'RTX\s*50[6-9]0')

def process_data(logger, products):
    if len(products) > 0:
      database_functions.update_insert_products(['name', 'price', 'url', 'image', 'shop_id', 'shop_name', 'brand'], products)
      logger.info("Se han insertado nuevos datos")

    

async def scrape_data(logger, response):

    products  = response.xpath("//div[contains(@id,'list-category-product')]//article//figure//a")
    if not products:
        return []

    update_products = []

    for product in products:
        name = product.xpath("./@data-itemname")
        if not name:
            logger.warning(error.PRODUCT_NAME_NOT_FOUND)
            continue
        name = str(auxiliary_inputs.fix_name(name[0]))

        is_amd    = False
        is_nvidia = False
        if nvidia_pattern.search(name):
            brand = 'nvidia'
            is_nvidia = True

        if amd_pattern.search(name):
            brand = 'amd'
            is_amd = True

        if not is_amd and not is_nvidia:
            continue
        
        code = product.xpath("./@data-itemid")
        if not code:
            logger.warning(error.CODE_NOT_FOUND)
            continue
        code = int(parse_number(code[0]))

        price = product.xpath("./@data-itemprice")
        if not price:
            logger.warning(error.PRODUCT_PRICE_NOT_FOUND)
            continue
        price = parse_number(price[0])


        url = product.xpath("./@href")
        if not url:
            logger.warning(error.URL_NOT_FOUND)
            continue
        url = WEB + url[0]

        image = product.xpath(".//img/@src")
        if not image:
            logger.warning(error.PRODUCT_IMG_NOT_FOUND)
            continue
        image = image[0].split('?')[0]


        product = (name, price, url, image, code, 'Coolmod', brand)
        update_products.append(product)
        continue

    return update_products


async def main(logger):
  url = 'https://www.coolmod.com/tarjetas-graficas/?pagina=1'
  try:
    conn = aiohttp.TCPConnector(limit=60)
    timeout = aiohttp.ClientTimeout(total=30)
    async with aiohttp.ClientSession(connector=conn, timeout=timeout, headers=HEADERS) as session:
        
      current_page = 0
      while True:
          current_page += 1

          response = await requests_handler.get(logger, session, url)
          if not response:
              continue

          try:
              response = lxml.html.fromstring(response)
          except:
              logger.error(error.parse_html(url))
              continue

          products = await scrape_data(logger, response)
          if len(products) == 0:
              break

          next_page = current_page + 1
          logger.info(valid.actual_total_pages(current_page, next_page, url))
          
          url = url.replace(f"pagina={current_page}", f"pagina={next_page}")

          products = await functions.download_save_images(logger, session, products, IMAGES_FOLDER)
          process_data(logger, products)

          wait_time = random.randint(200, 500) / 1000
          time.sleep(wait_time)


  except asyncio.exceptions.TimeoutError:
      logger.error(error.TIMEOUT_ERROR)
