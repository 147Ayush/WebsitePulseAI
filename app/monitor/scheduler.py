import asyncio, logging
from app.core.config import settings
from app.monitor.worker import MonitorWorker
logger=logging.getLogger(__name__)
class MonitorScheduler:
    def __init__(self): self.task=None; self.stop_event=asyncio.Event(); self.worker=MonitorWorker()
    async def start(self):
        if self.task and not self.task.done(): return
        self.stop_event.clear(); self.task=asyncio.create_task(self._loop())
    async def stop(self):
        self.stop_event.set()
        if self.task:
            await self.task; self.task=None
    async def _loop(self):
        while not self.stop_event.is_set():
            try: await self.worker.run_once()
            except Exception: logger.exception("Monitor cycle failed")
            try: await asyncio.wait_for(self.stop_event.wait(),timeout=settings.monitor_interval_seconds)
            except asyncio.TimeoutError: pass
monitor_scheduler=MonitorScheduler()
