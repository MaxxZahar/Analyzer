north = [
    {"suit": "hearts", "value": "3", "status": "active", "id": 28},
    {"suit": "diamonds", "value": "T", "status": "active", "id": 22},
    {"suit": "clubs", "value": "4", "status": "active", "id": 3},
    {"suit": "spades", "value": "7", "status": "active", "id": 45},
    {"suit": "spades", "value": "6", "status": "active", "id": 44},
    {"suit": "hearts", "value": "4", "status": "active", "id": 29},
    {"suit": "diamonds", "value": "5", "status": "active", "id": 17},
    {"suit": "hearts", "value": "Q", "status": "active", "id": 37},
    {"suit": "clubs", "value": "6", "status": "active", "id": 5},
    {"suit": "diamonds", "value": "4", "status": "active", "id": 16},
    {"suit": "diamonds", "value": "A", "status": "active", "id": 26},
    {"suit": "clubs", "value": "9", "status": "active", "id": 8},
    {"suit": "clubs", "value": "A", "status": "active", "id": 13},
]

north.sort(reverse=True, key=lambda card: card["id"])


print(north)
