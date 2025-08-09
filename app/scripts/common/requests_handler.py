import asyncio

import aiohttp
import app.scripts.common.error_messages as error
import app.scripts.common.valid_messages as valid


async def get(logger, session, url, proxy=None, max_redirects=10):
    try:
        async with session.get(url, proxy=proxy, max_redirects=max_redirects) as response:
            status_code = response.status
            if not status_code == 200:
                logger.error(error.code_not_200(url, status_code))
                return False

            response = await response.text()

        logger.info(valid.url_successful(url))
        return response

    except asyncio.exceptions.TimeoutError:
        logger.error(error.TIMEOUT_ERROR)

    except aiohttp.client.ClientConnectorError:
        logger.error(error.HTTP_PROXY_ERROR)

    except aiohttp.ClientError:
        logger.error(error.HTTP_PROXY_ERROR)

    except:
        logger.error("Error desconocido")

    return False


async def post(logger, session, url, data, headers, proxy=None):
    try:
        async with session.post(url, data=data, headers=headers, proxy=proxy) as response:
            status_code = response.status
            if not status_code == 200:
                logger.error(error.code_not_200(url, status_code))
                return False

            response = await response.text()

        logger.info(valid.url_successful(url))
        return response

    except asyncio.exceptions.TimeoutError:
        logger.error(error.TIMEOUT_ERROR)

    except aiohttp.client.ClientConnectorError:
        logger.error(error.HTTP_PROXY_ERROR)

    except:
        logger.error("Error desconocido")

    return False
