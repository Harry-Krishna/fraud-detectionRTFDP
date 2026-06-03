import joblib, sqlite3, time, json
import pandas as pd

ART = joblib.load("models/fraud_model.joblib")
MODEL, SCALER, FEATS = ART["model"], ART["scaler"], ART["features"]

def score_one(record: dict) -> dict:
    """record already contains the engineered feature values."""
    t0 = time.perf_counter()
    X = SCALER.transform(pd.DataFrame([record])[FEATS])
    prob = float(MODEL.predict_proba(X)[0, 1])
    latency_ms = (time.perf_counter() - t0) * 1000
    return {"fraud_probability": round(prob, 4),
            "flagged": prob > 0.5,
            "latency_ms": round(latency_ms, 2)}

def log_result(conn, record, result):
    conn.execute(
        "INSERT INTO scored (payload, probability, flagged, latency_ms) VALUES (?,?,?,?)",
        (json.dumps(record), result["fraud_probability"], int(result["flagged"]), result["latency_ms"]))
    conn.commit()

if __name__ == "__main__":
    # Replay the test set row-by-row to simulate a live stream
    from src.features import add_features, FEATURES
    df = add_features(pd.read_csv("data/fraudTest.csv", index_col=0)).head(1000)
    conn = sqlite3.connect("fraud.db")
    conn.execute("CREATE TABLE IF NOT EXISTS scored (id INTEGER PRIMARY KEY, payload TEXT, probability REAL, flagged INT, latency_ms REAL)")
    lat = []
    for _, row in df.iterrows():
        rec = row[FEATURES].to_dict()
        res = score_one(rec)
        log_result(conn, rec, res)
        lat.append(res["latency_ms"])
    print(f"Scored {len(lat)} txns | median latency = {pd.Series(lat).median():.2f} ms")