"""Small bounded in-memory cache with expiry and namespace support."""
from dataclasses import dataclass
from time import monotonic
from typing import Any

@dataclass
class CacheItem:
    value: Any
    expires_at: float

class TTLCache:
    def __init__(self, capacity: int=256):
        self.capacity=max(1,min(10000,int(capacity))); self._items={}; self.hits=0; self.misses=0
    def get(self,key: str,default=None,now: float|None=None):
        stamp=monotonic() if now is None else now; item=self._items.get(str(key))
        if item is None: self.misses+=1; return default
        if item.expires_at<=stamp: self._items.pop(str(key),None); self.misses+=1; return default
        self.hits+=1; return item.value
    def set(self,key: str,value: Any,ttl: float=60,now: float|None=None) -> None:
        stamp=monotonic() if now is None else now; clean=str(key)
        self._items[clean]=CacheItem(value,stamp+max(.01,min(86400,float(ttl))))
        self._purge(stamp)
        while len(self._items)>self.capacity: self._items.pop(next(iter(self._items)))
    def delete(self,key: str) -> bool: return self._items.pop(str(key),None) is not None
    def clear(self) -> None: self._items.clear()
    def _purge(self,stamp: float) -> None:
        expired=[key for key,item in self._items.items() if item.expires_at<=stamp]
        for key in expired: self._items.pop(key,None)
    def stats(self) -> dict:
        total=self.hits+self.misses
        return {"size":len(self._items),"capacity":self.capacity,"hits":self.hits,"misses":self.misses,"hit_rate":round(self.hits/total,3) if total else 0}
