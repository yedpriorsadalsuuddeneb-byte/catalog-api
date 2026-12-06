FROM python:3.12-slim AS build
WORKDIR /srv
COPY requirements-build.txt .
RUN pip install --no-cache-dir -r requirements-build.txt
COPY app ./app
COPY tools ./tools
COPY data/products.csv ./data/products.csv
RUN python -m tools.build_index 

FROM python:3.12-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt 
COPY app ./app
COPY --from=build /srv/data/catalog.pkl ./data/catalog.pkl
ENV PORT=8080
CMD exec uvicorn app.main:app --host 0.0.0.0 --port $PORT
