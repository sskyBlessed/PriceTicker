from enum import Enum


class Urls(Enum):
    get_all = "/price/all"
    get_all_by_time = "/price/by_time"
    get_last = "/price/last"
