from typing import List, Dict, Optional
from datetime import datetime
from pydantic import BaseModel


class Race(BaseModel):
    class_name  : Optional[str]      = None
    course      : Optional[str]      = None
    date        : Optional[datetime] = None
    distance    : Optional[int]      = None
    going       : Optional[str]      = None
    name        : Optional[str]      = None
    prize       : Optional[int]      = None
    race_index  : Optional[int]      = None
    race_number : Optional[int]      = None
    racecourse  : Optional[str]      = None
    rating      : Optional[str]      = None
    track       : Optional[str]      = None
    url         : Optional[str]      = None
    sec1_time   : Optional[float]    = None
    sec2_time   : Optional[float]    = None
    sec3_time   : Optional[float]    = None
    sec4_time   : Optional[float]    = None
    sec5_time   : Optional[float]    = None
    sec6_time   : Optional[float]    = None


class SectionalTime(BaseModel):
    date          : datetime
    horse_code    : str
    horse_id      : str
    horse_name    : str
    horse_number  : int
    lbw           : str
    position      : str
    position_final: str
    race_number   : int
    section       : int
    time          : float
    subtime1      : Optional[float] = None
    subtime2      : Optional[float] = None


class Result(BaseModel):
    actual_weight   : Optional[int] = None
    date            : datetime
    declar_horse_wt : Optional[int] = None
    draw            : Optional[int] = None
    finish_time     : Optional[float] = None
    horse_id        : str
    horse_name      : str
    horse_number    : Optional[int] = None
    jockey          : str
    jockey_id       : Optional[str] = None
    lbw             : Optional[str] = None
    position        : Optional[str] = None
    race_index      : int
    race_number     : int
    running_position: Optional[list[int]] = None
    trainer         : str
    trainer_id      : Optional[str] = None
    win_odds        : Optional[float] = None
