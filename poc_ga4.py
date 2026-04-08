from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import RunReportRequest
import pandas as pd
import os

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "key.json"

PROPERTY_ID = "530846895"


def fetch_data():
    client = BetaAnalyticsDataClient()

    request = RunReportRequest(
        property=f"properties/{PROPERTY_ID}",
        dimensions=[
            {"name": "date"},
            {"name": "country"},
            {"name": "deviceCategory"},
        ],
        metrics=[
            {"name": "sessions"},
            {"name": "activeUsers"},
        ],
        date_ranges=[{"start_date": "7daysAgo", "end_date": "today"}],
    )

    print("\n📡 Sending request to GA4 API...\n")

    response = client.run_report(request)

    # 🔥 API RESPONSE DETAILS
    print("✅ API RESPONSE RECEIVED\n")

    print("📊 Headers:")
    print("Dimensions:", [d.name for d in response.dimension_headers])
    print("Metrics:", [m.name for m in response.metric_headers])

    print("\n📈 Total Rows:", len(response.rows))

    data = []

    print("\n🔍 Sample Response Rows:\n")

    for i, row in enumerate(response.rows):
        record = {
            "date": row.dimension_values[0].value,
            "country": row.dimension_values[1].value,
            "device": row.dimension_values[2].value,
            "sessions": int(row.metric_values[0].value),
            "active_users": int(row.metric_values[1].value),
        }

        data.append(record)

        # Print first 5 rows only
        if i < 5:
            print(record)

    df = pd.DataFrame(data)

    return df


if __name__ == "__main__":
    df = fetch_data()

    if df.empty:
        print("\n⚠️ No data returned from API")
    else:
        print(f"\n✅ Extracted {len(df)} rows")

        df.to_csv("ga4_output.csv", index=False)
        print("📁 Saved as ga4_output.csv")