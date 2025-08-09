DB_PRODUCTS_UPDATED = "Se han actualizado todos los productos en la DB"
DB_OPERATION_VALID = "Se ha completado la actualización en la DB"
USER_ADDED_DB = "Usuario añadido a la base de datos."
PRODUCT_IMG_DOWNLOADED = "Se han descargado las imagenes"
VALID_PRODUCTS_DATA = "Se han descargado los datos de los productos"


def url_successful(url):
    return f"Se ha consultado {url} correctamente"


def actual_total_pages(current_page, total_page, url, proxy=None):
    return f"current_page: {current_page} - total_page: {total_page} - proxy: {proxy} - {url}"


def actual_next_page(current_page, next_page, url, proxy=None):
    return f"current_page: {current_page} - next_page: {next_page} - proxy: {proxy} - {url}"


def db_success(func_name, module):
    return f"{func_name} de {module} - ejecutado correctamente"


def proxy_used(proxy):
    return f"Proxy utilizado {proxy}"


def register_msg(product_name, product_group, product_link, product_code=None):
    if product_code:
        return f"Se registra una {product_name} como {product_group} - URL: {product_link} - url_code: {product_code}"
    return f"Se registra una {product_name} como {product_group} - URL: {product_link}"


def product_updated(product_name, product_link, product_stock, product_price=None, product_code=None):
    if product_code:
        return f"Se actualiza {product_name} - url_code: {product_code} - product_stock: {product_stock} - Precio: {product_price} - {product_link}"
    return f"Se actualiza {product_name} - Stock: {product_stock} - Precio: {product_price} - {product_link}"


def product_removed(product_link, msg):
    return f"El enlace ha sido eliminado: {product_link} - {msg}"


def product_stock_updated(product_stock, product_price, product_code, msg=None):
    return f"Se actualiza code: {product_code} - stock: {product_stock} - precio: {product_price} - {msg}"


def product_stock_msg(product_name, product_link, product_stock, product_price, product_code=None, msg=None):
    if product_code:
        return f"Se actualiza {product_name} - url_code: {product_code} - product_stock: {product_stock} - Precio: {product_price} - {product_link} - {msg}"
    return f"Se actualiza {product_name} - Stock: {product_stock} - Precio: {product_price} - {product_link} - {msg}"


def product_price_updated(product_link, product_price):
    return f"Se actualiza {product_link} - Precio: {product_price}"


def products_received(value):
    return f"Se han recibido un total de {value} productos"


def responses_received(value):
    return f"Se han recibido un total de {value} respuestas"


def categories_received(value):
    return f"Se han recibido un total de {value} categorias"


def gpu_received(value):
    return f"Se han recibido un total de {value} gráficas"


def products_updated(value):
    return f"Se han actualizado {value} productos"


def products_stock(value):
    return f"Hay un total de {value} productos en stock"


def products_inserted(value):
    return f"Se han insertado {value} productos"


def url_quantity(value):
    return f"Cantidad de enlaces ha procesar: {value}"


def status_code(status_code):
    return f"El status code recibido: {status_code}"


def products_quantity(value):
    return f"Cantidad de productos ha procesar: {value}"


def link_name_updated(product_link, product_name):
    return f"Se ha actualizado el enlace: {product_link} - con nombre: {product_name}"


def nvidia_custom_msg(data, msg):
    return f"API - {data.get('region')} - {data.get('name')} - {msg} - Precio: {data.get('price')} - Stock: {data.get('stock')} - URL: {data.get('url')}"


def product_valid(product):
    return f"Producto válido: {product}"
