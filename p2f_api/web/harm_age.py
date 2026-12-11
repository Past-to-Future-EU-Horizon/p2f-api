# Batteries included libraries
import uuid
from typing import Optional, List, Annotated
from inspect import stack

# Third Party Libraries
from fastapi import Body, APIRouter, Request

from p2f_api.apilogs import logger, fa
from ..service import harm_age
from .temp_accounts import combined_auth, api_token_annotation
from web.response_models import json_and_table
from p2f_pydantic.harm_age import HARM_Rec_Age

tag_name = "HARM Age"

router = APIRouter(prefix="/harm-data-age", tags=[tag_name])

tag_metadata = {"name": tag_name,
                "description": 
                """HARM Age is a data model to associate an Age (in years) to a record object. 

HARM Ages have the following attributes:

* fk_record_hash : the hash of the record this age is associated with [Required]
* age_mean : the age of the record in integer years before the reference zero (see attribute below) [Required]
* reference_zero : The modern calendar year for the 0 years before present of the age object. Usually 1950 or 2000 [Required]
* age_recent : The more recent estimate of the age if the age includes a confidence interval. [Optional]
* age_older : the more older estimate of the age if the age includes a confidence interval. [Optional]"""}

# List
@router.get("/", operation_id="age-list", responses=json_and_table)
def list_harm_ages(
    auth: api_token_annotation,
    req: Request,
    recent_year_search: Optional[int] = None,
    older_year_search: Optional[int] = None,
    dataset_id: Optional[uuid.UUID] = None,
) -> List[HARM_Rec_Age]:
    logger.debug(f"{fa.background}{fa.get} {__name__} {stack()[0][3]}()")
    output_format = req.headers.get("Accept", "application/json")
    return harm_age.list_harm_ages(
        recent_year_search=recent_year_search,
        older_year_search=older_year_search,
        dataset_id=dataset_id, 
        output_format=output_format
    )

# Get
@router.get("/{record_hash}", operation_id="age-get")
def get_harm_age(auth: api_token_annotation,
                 record_hash: Optional[str] = None) -> HARM_Rec_Age:
    logger.debug(f"{fa.web}{fa.get} {__name__} {stack()[0][3]}()")
    return harm_age.get_harm_age(record_hash=record_hash)

# Create
@router.post("/", operation_id="age-create")
def create_new_HARM_Data_Age(auth: api_token_annotation,
                             new_harm_age: HARM_Rec_Age) -> HARM_Rec_Age:
    logger.debug(f"{fa.web}{fa.create} {__name__} {stack()[0][3]}()")
    return harm_age.create_new_harm_data_age(new_harm_age=new_harm_age)

# Update
@router.put("/", include_in_schema=False, operation_id="age-update")
def update_age(auth: api_token_annotation,
               update_harm_age: HARM_Rec_Age) -> HARM_Rec_Age:
    logger.debug(f"{fa.web}{fa.update} {__name__} {stack()[0][3]}()")
    return harm_age.update_age(update_harm_age=update_harm_age)

# Delete
@router.delete("/{record_hash}", include_in_schema=False, operation_id="age-delete")
def delete_age(auth: api_token_annotation,
               record_hash: str) -> None:
    logger.debug(f"{fa.web}{fa.delete} {__name__} {stack()[0][3]}()")
    return harm_age.delete_age(record_hash=record_hash)
