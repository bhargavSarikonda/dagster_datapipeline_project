from dagster import (
    Definitions,
    load_assets_from_modules
)

from .assets import (
    ingestion,
    transformation,
    reporting
)

from .schedules import (
    daily_pipeline_job,
    daily_schedule
)

# Load all assets automatically
all_assets = load_assets_from_modules([
    ingestion,
    transformation,
    reporting
])

# Dagster Definitions
defs = Definitions(
    assets=all_assets,

    jobs=[
        daily_pipeline_job
    ],

    schedules=[
        daily_schedule
    ]
)