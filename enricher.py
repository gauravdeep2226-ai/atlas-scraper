import logging
from state import State 

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("enricher")

def enrich_permits(state: State) -> State:
    logger.info("node enrich_permits: started")
    for row in state.rows:
        if row.age_days is None:
            row.freshness = None
        elif row.age_days < 60:
            row.freshness = "hot"
        elif row.age_days < 180:
            row.freshness = "warm"
        else:
            row.freshness = "cold"
    logger.info(f"done: rows={len(state.rows)}, errors={len(state.errors)}")
    return state

