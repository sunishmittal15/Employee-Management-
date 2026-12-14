FROM python:3.12-slim

WORKDIR /EmpMgmt

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY EmpMgmt.py .

COPY templates/ templates/

EXPOSE 5000

CMD ["python", "EmpMgmt.py"]