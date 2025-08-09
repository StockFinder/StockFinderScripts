from datetime import datetime

# import app.scripts.stock.stock_aussar as stock_aussar
import app.scripts.stock.stock_coolmod as stock_coolmod
# import app.scripts.stock.stock_ldlc as stock_ldlc
# import app.scripts.stock.stock_neobyte as stock_neobyte
# import app.scripts.stock.stock_nvidia_api as stock_nvidia_api
# import app.scripts.stock.stock_speedler as stock_speedler

MODULES_DICT = {
    # "Aussar": {"module": stock_aussar, "async": True},
    # "Casemod": {"module": stock_casemod, "async": True},
    "Coolmod": {"module": stock_coolmod, "async": True},
    # "IzarMicro": {"module": stock_izarmicro, "async": True},
    # "LDLC": {"module": stock_ldlc, "async": True},
    # "Neobyte": {"module": stock_neobyte, "async": True},
    # "Nvidia": {"module": stock_nvidia_api, "async": True},
    # "Speedler": {"module": stock_speedler, "async": True},
    # "Versus Gamers": {"module": stock_vsgamers, "async": True},
}

async def start(service_name, logger):
    t0 = datetime.now()
    logger.info(f"The Scrape of {service_name} for checking the stock will start")

    module_selected = MODULES_DICT.get(service_name).get("module")
    async_func = MODULES_DICT.get(service_name).get("async")

    if async_func:
        await module_selected.main(logger=logger)
    else:
        module_selected.main(logger=logger)

    t1 = datetime.now()
    elapsed_time = float(round((t1 - t0).total_seconds() * 1000))
    logger.info(f"The Scrape of {service_name} has finished - elapsed_time: {elapsed_time} ms")


