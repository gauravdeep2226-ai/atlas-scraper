import json
import logging

from state import State, PermitRow

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("parser")

def parse_permits(state: State) -> State:
    logger.info("node parse_permits: started")
    data = json.loads(state.raw_data)

    for record in data["results"]:
        try:
            row = PermitRow(
                permit_id=record["permitnumber"],
                address=record["address"],
                permit_type=record["typeofwork"],
                description=record.get("projectdescription"),
                filed_date=record["permitnumbercreateddate"],
                issued_date=record.get("issuedate"),
                value=record.get("projectvalue"),
                applicant=record.get("applicant"),
                applicant_address=record.get("applicantaddress"),
                geolocalarea=record.get("geolocalarea"),
            )
            state.rows.append(row)
        except Exception as e:
            pid = record.get("permitnumber", "UNKNOWN")
            state.errors.append(f"record {pid} failed: {e}")
            logger.error(f"record {pid} failed: {e}")

    logger.info(f"done: rows={len(state.rows)}, errors={len(state.errors)}")
    return state
