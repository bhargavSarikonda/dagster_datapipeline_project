from dagster import (
    define_asset_job,
    ScheduleDefinition
)

# Asset Job
daily_pipeline_job = define_asset_job(
    name="daily_pipeline_job",
    selection="*"
)

# Schedule
daily_schedule = ScheduleDefinition(
    job=daily_pipeline_job,
    cron_schedule="0 6 * * *"
)