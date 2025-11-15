# Barcelona Bike-Share Analytics Dashboard

A complete data pipeline and interactive web dashboard for analyzing 13M+ records from the Barcelona "Bicing" bike-share service.

This project was built to demonstrate proficiency with a modern data stack, including data processing, UI/UX, unit testing, and containerization.

![Dashboard Screenshot](images/chart.png)

## 🛠️ Technologies Used

* **Data Pipeline:** Polars
* **Interactive UI:** Solara
* **Plotting:** Plotly
* **Testing:** Pytest
* **Containerization:** Docker

## 🚀 How to Run

### 1. With Docker (Recommended)

1.  **Build the image:**
    ```bash
    docker build -t barca-dashboard .
    ```
2.  **Run the container:**
    ```bash
    docker run -p 8765:8765 barca-dashboard
    ```
3.  Open `http://localhost:8765` in your browser.

### 2. Run Locally

1.  **Clone & Install:**
    ```bash
    git clone [your-github-repo-url]
    cd barcabike_dashboard
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    ```
2.  **Download the Data:**
    * Download the 2024 data from [Kaggle](https://www.kaggle.com/datasets/edomingo/bicing-stations-dataset-bcn-bike-sharing) and place the CSVs in a `data/` folder.

3.  **Run the Pipeline:**
    ```bash
    python process_data.py
    ```

4.  **Run the App:**
    ```bash
    python -m solara run app.py
    ```