"""Synchronous in-process domain event dispatcher."""
from collections import defaultdict
from collections.abc import Callable

class EventBus:
    def __init__(self): self._handlers=defaultdict(list); self._history=[]
    def subscribe(self,event_name: str,handler: Callable) -> Callable:
        if not callable(handler): raise TypeError("handler must be callable")
        self._handlers[str(event_name)].append(handler)
        def unsubscribe():
            try: self._handlers[str(event_name)].remove(handler); return True
            except ValueError: return False
        return unsubscribe
    def publish(self,event_name: str,payload: dict|None=None) -> list[dict]:
        name=str(event_name); event={"name":name,"payload":dict(payload or {})}
        self._history.append(event)
        if len(self._history)>500: self._history.pop(0)
        outcomes=[]
        for handler in tuple(self._handlers.get(name,())):
            try: handler(dict(event["payload"])); outcomes.append({"ok":True})
            except Exception as exc: outcomes.append({"ok":False,"error":type(exc).__name__})
        return outcomes
    def listener_count(self,event_name: str|None=None) -> int:
        if event_name is not None: return len(self._handlers.get(str(event_name),()))
        return sum(len(items) for items in self._handlers.values())
    def recent(self,limit: int=20) -> list[dict]:
        return [{"name":item["name"],"payload":dict(item["payload"])} for item in self._history[-max(1,min(100,int(limit))):]]
    def clear_history(self) -> None: self._history.clear()
