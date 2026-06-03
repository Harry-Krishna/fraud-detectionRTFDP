import numpy as np, pandas as pd

def add_features(df):
    df = df.copy()
    df["ts"] = pd.to_datetime(df["trans_date_trans_time"])
    df = df.sort_values(["cc_num", "ts"]).reset_index(drop=True)

    # --- Time features ---
    df["hour"]    = df.ts.dt.hour
    df["dayofweek"] = df.ts.dt.dayofweek

    # --- Distance between cardholder home and merchant (Haversine, km) ---
    R, p = 6371, np.pi/180
    a = (0.5 - np.cos((df.merch_lat-df.lat)*p)/2
         + np.cos(df.lat*p)*np.cos(df.merch_lat*p)*(1-np.cos((df.merch_long-df.long)*p))/2)
    df["distance_km"] = 2*R*np.arcsin(np.sqrt(a))

    # --- Behavioural baseline: z-score of amount vs this card's own history ---
    # shift() avoids leakage (don't use the current txn in its own baseline)
    g = df.groupby("cc_num")["amt"]
    mean_ = g.transform(lambda s: s.shift().expanding().mean())
    std_  = g.transform(lambda s: s.shift().expanding().std())
    df["amt_zscore"] = ((df["amt"] - mean_) / std_).fillna(0).replace([np.inf,-np.inf], 0)

    # --- Velocity: how many txns this card made in the last hour / 24h ---
    d = df.set_index("ts")
    df["txns_1h"]  = d.groupby("cc_num")["amt"].rolling("1h").count().reset_index(level=0, drop=True).values
    df["txns_24h"] = d.groupby("cc_num")["amt"].rolling("24h").count().reset_index(level=0, drop=True).values

    return df

FEATURES = ["amt","hour","dayofweek","distance_km","amt_zscore","txns_1h","txns_24h"]