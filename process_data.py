import os
import polars as pl

def main():
    print("Polars script started. Loading data...")

    input_path = "data/*.csv" 
    output_dir = "processed_data"
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Let Polars auto-detect the schema. It's correctly finding 'last_reported' as i64.
    df = pl.read_csv(
        input_path, 
        ignore_errors=True
    )
    
   
    df = df.with_columns(
        pl.from_epoch(pl.col("last_reported"), time_unit="s").alias("datetime")
    )

    df = df.filter(pl.col("datetime").is_not_null() & pl.col("station_id").is_not_null())

    print(f"Successfully loaded data. Found {len(df)} total records.")

    print("Running Analysis 1: Popular Stations...")
    popular_stations_df = df.group_by("station_id") \
                            .agg(pl.len().alias("activity_count")) \
                            .sort("activity_count", descending=True) \
                            .limit(30)

    print("Running Analysis 2: Activity per Hour...")
    activity_per_hour_df = df.group_by(pl.col("datetime").dt.hour().alias("hour_of_day")) \
                             .agg(pl.len().alias("activity_count")) \
                             .sort("hour_of_day")

    print("Saving results to CSV...")
    
    popular_stations_df.write_csv(
        f"{output_dir}/popular_stations.csv"
    )
    
    activity_per_hour_df.write_csv(
        f"{output_dir}/activity_per_hour.csv"
    )

    print(f"Successfully processed data and saved results to '{output_dir}' directory.")

if __name__ == "__main__":
    main()