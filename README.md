# AI API of your very own

You can build and deploy any AI API you want.
You can sell it for $$$

## Installation
```shell
pip install -r requirements.txt
```

## Dev server
```shell
fastapi dev main.py
```

## Production Deploy
```shell
uvicorn main:app
```

## Benchmarking

Benchmark just the server
```shell
ab -n 10000 -c 100 http://0.0.0.0:8000/
```

Benchmark the AI 
```shell
ab -n 10000 -c 100 -p data.json -T application/json http://0.0.0.0:8000/nlp
```
