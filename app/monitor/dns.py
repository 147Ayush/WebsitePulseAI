import asyncio, socket
async def resolve_hostname(hostname:str):
    loop=asyncio.get_running_loop(); infos=await loop.getaddrinfo(hostname,None,type=socket.SOCK_STREAM); return sorted({x[4][0] for x in infos})
