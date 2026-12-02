# Sample API Request

## Endpoint
POST /predict

## URL
http://127.0.0.1:8000/predict

## Request Type
multipart/form-data

## Parameter

| Parameter | Type | Description |
|---|---|---|
| file | Image | JPEG, PNG or WEBP image |

## Example using Python

```python
import requests

url = "http://127.0.0.1:8000/predict"

with open("000000000042.jpg", "rb") as image:
    response = requests.post(
        url,
        files={"file": ("000000000042.jpg", image, "image/jpeg")}
    )

print(response.status_code)
print(response.json())
```

## Expected Status
200 OK
