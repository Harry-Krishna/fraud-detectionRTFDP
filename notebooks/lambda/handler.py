import json, boto3, joblib, io
import pandas as pd

s3 = boto3.client("s3")
ART = joblib.load("/var/task/fraud_model.joblib")
MODEL, SCALER, FEATS = ART["model"], ART["scaler"], ART["features"]

def handler(event, context):
    rec = event["Records"][0]["s3"]
    bucket, key = rec["bucket"]["name"], rec["object"]["key"]
    obj = s3.get_object(Bucket=bucket, Key=key)
    df = pd.read_csv(io.BytesIO(obj["Body"].read()))
    df["fraud_probability"] = MODEL.predict_proba(SCALER.transform(df[FEATS]))[:, 1]
    df["flagged"] = df["fraud_probability"] > 0.5
    out = io.StringIO(); df.to_csv(out, index=False)
    s3.put_object(Bucket=bucket, Key=f"scored/{key.split('/')[-1]}", Body=out.getvalue())
    return {"statusCode": 200, "scored_rows": len(df)}