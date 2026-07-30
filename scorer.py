import logging
from datetime import date

from state import State

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("scorer")

def score_permits(state: State) -> State:
    logger.info("node score_permits: started")
    today = date.today()

    for row in state.rows:
        if row.issued_date:
            row.status = "issued"
            anchor = row.issued_date
        else:
            row.status = "pending"
            anchor = row.filed_date
        try: 
            row.age_days = (today - date.fromisoformat(anchor)).days
        except Exception as e:
            state.errors.append(f"{row.permit_id}: bad date {anchor}: {e}")
            logger.error(f"{row.permit_id}: bad date {anchor}: {e}")

    logger.info(f"done: rows={len(state.rows)}, errors={len(state.errors)}")
    return state