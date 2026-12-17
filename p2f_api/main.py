# Batteries included libraries
import os
# Third Party Libraries
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
# from fastapi.security import APIKeyHeader
# Local libraries
from p2f_api.apilogs import logger, fa
from p2f_api.web import datasets
from p2f_api.web import harm_data_record
from p2f_api.web import harm_numerical
from p2f_api.web import harm_location
from p2f_api.web import harm_data_type
from p2f_api.web import harm_timeslice
from p2f_api.web import harm_species
from p2f_api.web import harm_age
from p2f_api.web import harm_reference
from p2f_api.web import export_clean_ddl
from p2f_api.web import link_git
from p2f_api.web import doi
from p2f_api.web import dq_comment
from p2f_api.web import age_model
from p2f_api.web import temp_accounts
from p2f_api.web import health
from p2f_api.web import keywords
from p2f_api.web import seasonality
from p2f_api.web import harm_ds_freq
from p2f_api.web import harm_ds_timecov
from p2f_api.web import harm_core
from p2f_api.service.temp_accounts import api_init
from p2f_pydantic import system as p2fsystem

tags_metadata_list = [
    datasets.tag_metadata,
    harm_data_record.tag_metadata,
    harm_age.tag_metadata, 
    harm_data_type.tag_metadata,
    age_model.tag_metadata,
    harm_ds_timecov.tag_metadata,
    harm_location.tag_metadata,
    harm_numerical.tag_metadata,
    harm_reference.tag_metadata,
    harm_species.tag_metadata,
    harm_timeslice.tag_metadata,
    keywords.tag_metadata,
    link_git.tag_metadata,
    seasonality.tag_metadata_ds,
    seasonality.tag_metadata_rec,
    temp_accounts.tag_metadata,
    harm_core.tag_metadata
]

app = FastAPI(
    title="Past to Future Dataset API",
    summary="APIs for the P2F team to share datasets and conform to a harmonized data model",
    version="0.0.148",
    openapi_tags=tags_metadata_list
)

logger.debug(f"{fa.background} {__name__}")
logger.debug("▶️  FastAPI() Started")

api_init()

# For Kubernetes heartbeat/healthchecks
app.include_router(health.router)

# Main data Types
app.include_router(datasets.router)
app.include_router(harm_data_record.router)
app.include_router(harm_numerical.router)
app.include_router(harm_data_type.router)
app.include_router(harm_location.router)
app.include_router(harm_timeslice.router)
app.include_router(harm_species.router)
app.include_router(harm_age.router)
app.include_router(harm_reference.router)
app.include_router(link_git.router)
app.include_router(doi.router)
app.include_router(age_model.router)
app.include_router(keywords.router)
app.include_router(seasonality.router_ds)
app.include_router(seasonality.router_rec)
app.include_router(harm_ds_timecov.router)
app.include_router(harm_ds_freq.router)
# app.include_router(dq_comment.router)
app.include_router(temp_accounts.router)
app.include_router(harm_core.router)

@app.get("/version")
def get_api_metadata() -> p2fsystem.API_Metadata:
    minimum_p2f_client_py = p2fsystem.Semantic_Version(major=0, 
                                                       minor=0, 
                                                       patch=48)
    api_version = p2fsystem.Semantic_Version(major=0, 
                                             minor=0, 
                                             patch=148)
    return_class = p2fsystem.API_Metadata(pyclient_minimum_version=minimum_p2f_client_py, 
                                          api_system_version=api_version)
    return return_class

@app.get("/", include_in_schema=False)
def redirect_to_docs():
    return RedirectResponse(url="/docs")

# Debugging features
P2F_DDL = False
P2F_DDL_TEXT = os.getenv("P2F_DDL", default="False")
if P2F_DDL_TEXT == "True":
    P2F_DDL = True
if P2F_DDL:
    app.include_router(export_clean_ddl.router)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app=app)
