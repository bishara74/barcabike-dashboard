import polars as pl
import solara
import plotly.express as px

try:
    popular_stations = pl.read_csv("processed_data/popular_stations.csv")
    activity_per_hour = pl.read_csv("processed_data/activity_per_hour.csv")
except FileNotFoundError:
    print("ERROR: Processed data files not found. Run 'python process_data.py' first.")
    popular_stations = pl.DataFrame()
    activity_per_hour = pl.DataFrame()


@solara.component
def Page():
    solara.Title("Barcelona Bike-Share Analytics 🚲")

    with solara.Card("Top 30 Busiest Stations"):
        
  
        df_stations = popular_stations.with_columns(
            pl.col("station_id").cast(pl.Utf8)
        )

        fig_stations = px.bar(
            df_stations, 
            x="station_id", 
            y="activity_count", 
            title="Busiest Stations by Activity",
            labels={"station_id": "Station ID", "activity_count": "Total Activity Logs"}
        )
        solara.FigurePlotly(fig_stations)

    with solara.Card("Bike Activity by Hour of Day"):
        fig_activity = px.line(
            activity_per_hour, 
            x="hour_of_day", 
            y="activity_count", 
            title="Activity Throughout the Day",
            labels={"hour_of_day": "Hour of Day", "activity_count": "Total Activity Logs"}
        )
        solara.FigurePlotly(fig_activity)