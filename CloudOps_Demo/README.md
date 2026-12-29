# Order Service

FastAPI checkout service for a CloudOps AI investigation exercise. All prices use whole Indian rupees. Orders below ₹500 pay ₹40 delivery. Orders of ₹500 or more qualify for free delivery.

## Run locally
Use Python 3.12 in a virtual environment.

```powershell
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m uvicorn app.main:app --port 8000
```

Open http://127.0.0.1:8000/docs and try GET /checkout with 499, 500 and 501. Negative subtotals must return HTTP 422. No database, credentials or external service is needed.

## Continuous integration
Order Service CI runs the test suite on pushes, pull requests and manual dispatch. It builds the Docker image only after tests pass. The initial exercise includes one intentional failing test case. Preserve the test expectations when correcting the application.
