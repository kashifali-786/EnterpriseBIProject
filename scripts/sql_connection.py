import pyodbc

conn = pyodbc.connect(
    'DRIVER={ODBC Driver 18 for SQL Server};'
    'SERVER=localhost;'
    'DATABASE=SalesDB;'
    'Trusted_Connection=yes;'
     'TrustServerCertificate=yes;'
)

cursor = conn.cursor()