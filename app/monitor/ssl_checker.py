import asyncio, ssl, socket
from datetime import datetime, timezone
async def inspect_ssl(hostname:str,port:int=443):
    ctx=ssl.create_default_context()
    def work():
        with socket.create_connection((hostname,port),timeout=10) as raw:
            with ctx.wrap_socket(raw,server_hostname=hostname) as s: return s.getpeercert()
    cert=await asyncio.to_thread(work); expires=datetime.strptime(cert["notAfter"],"%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc); return {"valid":True,"expires_at":expires,"days_remaining":(expires-datetime.now(timezone.utc)).days,"issuer":dict(x[0] for x in cert.get("issuer",())).get("organizationName")}
