from enum import Enum
class Intent(str, Enum):
    ACCUSE = "accuse"
    DEFEND = "defend"
    QUESION = "question" 
    STAY_SILENT = "stay_silent"