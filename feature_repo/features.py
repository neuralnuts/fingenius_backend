from datetime import timedelta
from feast import Entity, FeatureView, Field, FileSource
from feast.types import Float32, Int64

# Define an entity for the user
user = Entity(name="user", join_keys=["user_id"])

# Define a source for the transaction stats (in production this would be Iceberg/Data Warehouse)
# For this MVP, we use a parquet file
transaction_stats_source = FileSource(
    name="transaction_stats_source",
    path="data/transaction_stats.parquet",
    timestamp_field="event_timestamp",
    created_timestamp_column="created_timestamp",
)

# Define a Feature View for User Spending Stats
user_spending_view = FeatureView(
    name="user_spending_stats",
    entities=[user],
    ttl=timedelta(days=30),
    schema=[
        Field(name="avg_daily_spend", dtype=Float32),
        Field(name="max_transaction_amount", dtype=Float32),
        Field(name="transaction_count_30d", dtype=Int64),
        Field(name="zomato_spend_ratio", dtype=Float32), # Specific for our insights
    ],
    online=True,
    source=transaction_stats_source,
    tags={"team": "rupeeq_risk"},
)

# Define a Feature View for Credit/Rupeeq Score Inputs
rupeeq_score_inputs = FeatureView(
    name="rupeeq_score_inputs",
    entities=[user],
    ttl=timedelta(days=90),
    schema=[
        Field(name="bounced_checks_count", dtype=Int64),
        Field(name="savings_balance_ratio", dtype=Float32),
        Field(name="loan_repayment_consistency", dtype=Float32),
    ],
    online=True,
    source=transaction_stats_source, # Simplifying to same source for MVP
    tags={"team": "rupeeq_risk"},
)
