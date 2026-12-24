from enum import Enum

class PacanidoSync_collection(str, Enum):
    People = "people",
    Studios = "studios",
    Videos = "videos",
    Tags = "tags",
    Categories = "categories",
    Sources = "sources",
    HashIndex = "hashIndex",

