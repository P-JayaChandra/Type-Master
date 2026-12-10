"""Simple action cooldown tracker for UI and API rate shaping."""
from time import monotonic

class CooldownTracker:
    def __init__(self): self._last={}
    def ready(self,key: str,seconds: float,now: float|None=None) -> bool:
        stamp=monotonic() if now is None else float(now)
        previous=self._last.get(str(key))
        return previous is None or stamp-previous>=max(0,float(seconds))
    def consume(self,key: str,seconds: float,now: float|None=None) -> bool:
        stamp=monotonic() if now is None else float(now)
        if not self.ready(key,seconds,stamp): return False
        self._last[str(key)]=stamp; return True
    def remaining(self,key: str,seconds: float,now: float|None=None) -> float:
        stamp=monotonic() if now is None else float(now); previous=self._last.get(str(key))
        return 0.0 if previous is None else max(0.0,float(seconds)-(stamp-previous))
    def forget(self,key: str) -> None: self._last.pop(str(key),None)
    def clear(self) -> None: self._last.clear()
