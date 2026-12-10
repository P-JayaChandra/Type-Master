"""Locale selection and safe interpolation for interface messages."""
from string import Formatter

SUPPORTED_LOCALES=("en","te","hi")
MESSAGES={
 "en":{"race_ready":"Ready to race","race_finished":"Race finished","accuracy":"Accuracy","speed":"Speed","practice":"Practice"},
 "te":{"race_ready":"పందెానికి సిద్ధం","race_finished":"పందెం పూర్తయింది","accuracy":"ఖచ్చితత్వం","speed":"వేగం","practice":"ప్రాక్టీస్"},
 "hi":{"race_ready":"दौड़ के लिए तैयार","race_finished":"दौड़ पूरी हुई","accuracy":"सटीकता","speed":"गति","practice":"अभ्यास"},
}

def normalize_locale(value: str|None) -> str:
    candidate=str(value or "en").replace("_","-").split("-")[0].lower()
    return candidate if candidate in SUPPORTED_LOCALES else "en"

def translate(key: str,locale: str="en",**values) -> str:
    language=normalize_locale(locale); template=MESSAGES[language].get(str(key),MESSAGES["en"].get(str(key),str(key)))
    allowed={field for _,field,_,_ in Formatter().parse(template) if field}
    safe={name:str(value)[:80] for name,value in values.items() if name in allowed}
    try: return template.format(**safe)
    except (KeyError,ValueError): return template

def message_catalog(locale: str="en") -> dict:
    language=normalize_locale(locale)
    return dict(MESSAGES[language])

def locale_direction(locale: str) -> str:
    return "ltr"
