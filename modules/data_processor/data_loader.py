from .data_model import Race, SectionalTime, Result
from typing import List, Dict
import csv
from pathlib import Path
from datetime import datetime
from typing import Callable, Optional, DefaultDict
import logging


PARSE_MAP: DefaultDict[Callable, Callable] = {
    int     : int,
    float   : float,
    str     : str,
    datetime: lambda x: datetime.strptime(x, "%Y-%m-%d"),
}


class DataLoader:
    def __init__(self):
        self.races     : List[Race]          = []
        self.sectionals: List[SectionalTime] = []
        self.results   : List[Result]        = []

    @staticmethod
    def _parse(value: str, data_type: Callable):
        stripped = value.strip()
        if not stripped:
            return None
        
        parser = PARSE_MAP.get(data_type)
        if parser is None:
            raise ValueError(f"Unsupported data type: {data_type}")

        try:
            return parser(stripped)

        except ValueError as e:
            raise ValueError(f"Invalid {data_type.__name__}: '{stripped}'") from e

    def load_races(self, filename: str):
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    self.races.append(
                        Race(
                            class_name  = self._parse(row["class_name"], str),
                            course      = self._parse(row["course"], str),
                            date        = self._parse(row["date"], datetime),
                            distance    = self._parse(row["distance"], int),
                            going       = self._parse(row["going"], str),
                            name        = self._parse(row["name"], str),
                            prize       = self._parse(row["prize"], int),
                            race_index  = self._parse(row["race_index"], int),
                            race_number = self._parse(row["race_number"], int),
                            racecourse  = self._parse(row["racecourse"], str),
                            rating      = self._parse(row["rating"], str),
                            track       = self._parse(row["track"], str),
                            url         = self._parse(row["url"], str),
                            sec1_time   = self._parse(row["sec1_time"], float),
                            sec2_time   = self._parse(row["sec2_time"], float),
                            sec3_time   = self._parse(row["sec3_time"], float),
                            sec4_time   = self._parse(row["sec4_time"], float),
                            sec5_time   = self._parse(row["sec5_time"], float),
                            sec6_time   = self._parse(row["sec6_time"], float),
                        )
                    )
                except ValueError as e:
                    logging.error(f"Error loading race row: {row} - {e}")

                    continue  # skip invalid rows
            logging.info(f"Loaded {len(self.races)} races")

    def load_sectionals(self, filename: str):
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    self.sectionals.append(
                        SectionalTime(
                            date           = self._parse(row["date"], datetime),
                            horse_code     = self._parse(row["horse_code"], str),
                            horse_id       = self._parse(row["horse_id"], str),
                            horse_name     = self._parse(row["horse_name"], str),
                            horse_number   = self._parse(row["horse_number"], int),
                            lbw            = self._parse(row["lbw"], str),
                            position       = self._parse(row["position"], str),
                            position_final = self._parse(row["position_final"], str),
                            race_number    = self._parse(row["race_number"], int),
                            section        = self._parse(row["section"], int),
                            time           = self._parse(row["time"], float),
                            subtime1       = self._parse(row["subtime1"], float),
                            subtime2       = self._parse(row["subtime2"], float),
                        )
                    )
                except ValueError as e:
                    logging.error(f"Error loading sectional row: {row} - {e}")
                    continue

    def load_results(self, filename: str):
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    self.results.append(
                        Result(
                            actual_weight    = self._parse(row["actual_weight"], int),
                            date             = self._parse(row["date"], datetime),
                            declar_horse_wt  = self._parse(row["declar_horse_wt"], int),
                            draw             = self._parse(row["draw"], int),
                            finish_time      = self._parse(row["finish_time"], float),
                            horse_id         = self._parse(row["horse_id"], str),
                            horse_name       = self._parse(row["horse_name"], str),
                            horse_number     = self._parse(row["horse_number"], int),
                            jockey           = self._parse(row["jockey"], str),
                            jockey_id        = self._parse(row["jockey_id"], str),
                            lbw              = self._parse(row["lbw"], str),
                            position         = self._parse(row["position"], str),
                            race_index       = self._parse(row["race_index"], int),
                            race_number      = self._parse(row["race_number"], int),
                            running_position = [self._parse(r, int) for r in row["running_position"].split()],
                            trainer          = self._parse(row["trainer"], str),
                            trainer_id       = self._parse(row["trainer_id"], str),
                            win_odds         = self._parse(row["win_odds"], float),
                        )
                    )
                except ValueError as e:
                    logging.error(f"Error loading result row: {row} - {e}")
                    continue

    def index_races_by_date(self) -> Dict[datetime, List[Race]]:
        index: Dict[datetime, List[Race]] = {}
        for race in self.races:
            if race.date not in index:
                index[race.date] = []
            index[race.date].append(race)
        return index
    
    def index_results_by_horse(self) -> Dict[str, List[Result]]:
        index: Dict[str, List[Result]] = {}
        for result in self.results:
            if result.horse_id not in index:
                index[result.horse_id] = []
            index[result.horse_id].append(result)
        return index
    