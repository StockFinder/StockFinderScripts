DB_PRODUCTS_ERROR = "Ha fallado la actualizacion de los productos en la DB"
DB_OPERATION_ERROR = "Se ha producido un error al actualizar la DB"
PARTNUMBER_NOT_FOUND = "Partnumber not found"
TIMEOUT_ERROR = "Timeout - ending the task"
HTTP_PROXY_ERROR = ""

HTTP_CONNECTION_ERROR = ""
HTML_PARSE_ERROR = "Error al parsear el HTML"
JSON_ERROR = "JSON ERROR"
PROXY_ERROR = "PROXY ERROR"
CODE_NOT_FOUND = "CODE not found"
URL_NOT_FOUND = "URL not found"
PRODUCT_NOT_VALID = "Product not valid"
PRODUCT_NAME_NOT_FOUND = "Product name not found"
PRODUCT_PRICE_NOT_FOUND = "Product price not found"
PRODUCT_STOCK_NOT_FOUND = "Product stock not found"
PRODUCT_IMG_NOT_FOUND = "Product image not found"
CATEGORY_NOT_FOUND = "Categoría no válida"
USER_ALREADY_EXISTS = "Ya existe un usuario en la base de datos con ese ID, no sé añadirá."
ARTICLES_NOT_FOUND = "Sin articulos"
PRODUCT_DATA_NOT_FOUND = "Sin información del producto"
PRODUCT_NOT_ADDED = "No se ha añadido el producto en la DB"
GET_NOT_COMPLETED = "Petición no completada"
SPECS_NOT_FOUND = "Especificaciones no encontradas"
PCCOMP_IMAGES_NOT_VALIDATED = "Error al validar las imagenes"


def db_error(func_name, module, error):
    return f"Error en el {func_name} de {module} -> {error}"


def db_url_not_added(product_url):
    return f"No se ha añadido la url {product_url}"


def parse_html(product_link):
    return f"Error al parsear el HTML - {product_link}"


def parse_json(product_link):
    return f"Error al parsear el JSON - {product_link}"


def register_msg(product_name, product_group, product_link, product_code=None):
    if product_code:
        return f"Ha fallado el registro de una {product_name} como {product_group} - URL: {product_link} - url_code: {product_code}"
    return f"Ha fallado el registro de una {product_name} como {product_group} - URL: {product_link}"


def product_not_updated(product_link, product_name, product_price, product_stock):
    return f"Ha fallado la actualizacion de una {product_name} - {product_link} - Stock: {product_stock} - Precio: {product_price}"


def product_not_desired(product_name, product_link, msg):
    return f"Producto: {product_name} - {product_link} - {msg}"


def product_group_not_identified(product_link, product_name, product_code):
    return f"Sin identificar {product_name} - URL: {product_link} - url_code: {product_code}"


def product_bundle(product_name):
    return f"Product: {product_name} identified is a bundle"


def product_no_match(product_name):
    return f"Product: {product_name}  - No match"


def link_not_updated_no_name(product_link):
    return f"No se ha actualizado el enlace: {product_link} - sin nombre"


def code_not_200(product_link, status_code):
    return f"Status code is not 200: {status_code} - {product_link}"


def product_without_price(product_name, product_link, product_code=None):
    return f"Producto: {product_name} - product code: {product_code} - Link: {product_link} - SIN PRECIO"


def product_not_in_DB(product):
    return f"Producto: {product} - NO REGISTADO EN LA DB"
