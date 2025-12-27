from database import DB
import pandas as pd
import os
from dotenv import load_dotenv
load_dotenv()

db = DB(
    host="localhost",
    port=5432,
    database="postgres",
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD")
)


for file in os.listdir("silver"):
    df = pd.read_parquet(os.path.join("silver", file))

    db.create_table(
        file.replace(".parquet", ""),
        df.columns.tolist()
    )

    db.insert_data(
        file.replace(".parquet", ""),
        df
    )

