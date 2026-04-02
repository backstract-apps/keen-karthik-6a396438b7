

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-8e183353b84941d3a1a337c3696a1de6-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUxNDI2NzgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0ZWJmLTk2MDEtNzZmMi04NDk2LTlmMTI4MTIyYTQ1YyJdfSwicnciOnsibnMiOlsiMDE5ZDRlYmYtOTYwMS03NmYyLTg0OTYtOWYxMjgxMjJhNDVjIl19fSwicmlkIjoiYzE3MGVhNDgtOWYzYy00NjlhLTk3YTQtNWM1YjA0YzA1NzdiIn0.nwERi5KrKItNamGtIn9ZGjpoZuIda7MByn8eh6r1qAuhv3d8tiUXkhYN85jC8eOK4QbIXHjssQ84h6hUbHGUAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

