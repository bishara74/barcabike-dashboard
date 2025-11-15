import polars as pl
from polars.testing import assert_frame_equal

def analyze_hourly_activity(df):
    df_transformed = df.with_columns(
        pl.from_epoch(pl.col("last_reported"), time_unit="s").alias("datetime")
    )
    
    activity_per_hour = df_transformed.group_by(
        pl.col("datetime").dt.hour().alias("hour_of_day")
    ).agg(
        pl.len().alias("activity_count")
    ).sort("hour_of_day")
    
    return activity_per_hour

def test_hourly_aggregation():
    fake_data = pl.DataFrame({
        "station_id": [1, 2, 1],
        "last_reported": [1704096300, 1704096600, 1704100000] 
    })
    
    result = analyze_hourly_activity(fake_data)
    

    expected_result = pl.DataFrame({
        "hour_of_day": [8, 9],
        "activity_count": [2, 1]
    }, schema={"hour_of_day": pl.Int8, "activity_count": pl.UInt32})

    assert_frame_equal(result, expected_result)