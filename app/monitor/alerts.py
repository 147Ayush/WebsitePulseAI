import logging, aiohttp
logger=logging.getLogger(__name__)
async def send_webhook(url:str,payload:dict)->bool:
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(url,json=payload,timeout=10) as response: return 200<=response.status<300
    except Exception as exc: logger.warning("Webhook failed: %s",exc); return False
