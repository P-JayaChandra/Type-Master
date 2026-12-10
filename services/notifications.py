"""In-memory notification formatting, de-duplication and expiry."""
from dataclasses import dataclass
from time import time

@dataclass(frozen=True)
class Notification:
    notification_id: str
    category: str
    message: str
    created_at: float
    expires_at: float

class NotificationCenter:
    def __init__(self,maximum: int=100): self.maximum=max(1,min(1000,int(maximum))); self._items=[]
    def push(self,notification_id: str,category: str,message: str,ttl: int=3600,now: float|None=None) -> Notification:
        stamp=time() if now is None else float(now); key=str(notification_id)[:80]
        self.dismiss(key)
        item=Notification(key,str(category)[:30],str(message)[:240],stamp,stamp+max(1,min(604800,int(ttl))))
        self._items.append(item); self._items=self._items[-self.maximum:]
        return item
    def dismiss(self,notification_id: str) -> bool:
        before=len(self._items); self._items=[item for item in self._items if item.notification_id!=str(notification_id)]
        return len(self._items)<before
    def list_active(self,now: float|None=None) -> list[dict]:
        stamp=time() if now is None else float(now)
        self._items=[item for item in self._items if item.expires_at>stamp]
        return [{"id":x.notification_id,"category":x.category,"message":x.message,"created_at":x.created_at} for x in reversed(self._items)]
    def clear(self) -> int:
        count=len(self._items); self._items.clear(); return count
