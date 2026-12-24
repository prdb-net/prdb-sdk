from enum import Enum

class PacanidoSyncPage_mode(str, Enum):
    Snapshot = "snapshot",
    Changes = "changes",

