from enum import Enum

class PacanidoResult_status(str, Enum):
    Match = "match",
    Missing = "missing",
    Error = "error",

