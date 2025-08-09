import logging
import re

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
logger.propagate = False

SHOPS = ["aussar.es", "casemod.es", "coolmod.com", "izarmicro.net", "ldlc.com", "pccomponentes.com", "speedler.es", "vsgamers.es", "neobyte.es"]

def remove_spaces_until_char(input_string):
    start_index = 0
    end_index = len(input_string)

    # Find the starting index of non-space characters
    while start_index < end_index and input_string[start_index] == " ":
        start_index += 1

    # Find the ending index of non-space characters
    while end_index > start_index and (input_string[end_index - 1] == " "):
        end_index -= 1

    return input_string[start_index:end_index]

def remove_spaces_until_char_part_number(input_string):
    start_index = 0
    end_index = len(input_string)

    # Find the starting index of non-space characters
    while start_index < end_index and input_string[start_index] == " ":
        start_index += 1

    # Find the ending index of non-space characters
    while end_index > start_index and (input_string[end_index - 1] == " " or input_string[end_index - 1] == "-" ):
        end_index -= 1

    return input_string[start_index:end_index]


############
### CHECK_INPUT_URL
############
def get_shop_from_url(url):
    shopName = "Unknown"
    for shop in SHOPS:
        if url.find(shop) != -1:
            pos = shop.find(".")
            shopName = shop[:pos]

    return shopName

def pccomp_clear_url(url, shopName):
    if (shopName == "PCCOMPONENTES" or shopName == "PCCOMPONENTES REACONDICIONADOS") and "/amp/" in url:
        url = url.replace("/amp/", "/")

    if url.find("?") != -1:
        if shopName == "PCCOMPONENTES REACONDICIONADOS":
            return url
        url = url.split("?")[0]

    return url

############
### CHECK_NAMES
############

FORBIDDEN_CHARS = ["™", "®", "\n", "\r", "\t", "'", '"', " "]
FORBIDDEN_WORDS = [
    "TARJETA GRAFICA",
    "Memoria RAM",
    " - Tarjeta Gráfica",
    " - VGA",
    " -VGA",
    "GPU",
    "- Procesador",
    "- Fuente/PSU",
    "- Disco Duro M.2",
    "- Disco SSD",
    "- Disco Duro",
    "- Memoria",
    "- Placa Base",
    "- Portátil",
]


def fix_name(name, forbidden_words=None):
    if not name:
        return None
    if not forbidden_words:
        forbidden_words = ["VGA"] + FORBIDDEN_WORDS + FORBIDDEN_CHARS

    for word in forbidden_words:
        if word == " ":
            name = " ".join(name.split())
        elif word == "VGA" and name.find("EVGA") != -1:
            continue
        else:
            if len(name) > 1:
                compiled = re.compile(re.escape(word), re.IGNORECASE)
                name = compiled.sub("", name)
            else:
                name = name.replace(word, "")

    name = remove_spaces_until_char(name)

    split_name = name.split(" ")
    new_name_list = []
    name = ""
    for part in split_name:
        if part not in new_name_list:
            new_name_list.append(part)
            name += part + " "

    if name[len(name) - 1] == " ":
        name = name[: len(name) - 1]

    return name


def fix_name_soft(name):
    forbidden_list = FORBIDDEN_WORDS + FORBIDDEN_CHARS
    return fix_name(name, forbidden_list)


def fix_name_chars(name):
    forbidden_list = FORBIDDEN_CHARS + [" - "]
    return fix_name(name, forbidden_list)
