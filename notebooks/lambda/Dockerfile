FROM public.ecr.aws/lambda/python:3.11
COPY lambda/requirements.txt ./
RUN python -m pip install --upgrade pip setuptools wheel && pip install -r requirements.txt
COPY lambda/handler.py models/fraud_model.joblib ./
CMD ["handler.handler"]