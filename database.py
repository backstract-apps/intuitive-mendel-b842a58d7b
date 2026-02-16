

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-bad87900e7c54faaa13b14a65d76a44d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzEyMzE5NjYsInAiOnsicm9hIjp7Im5zIjpbImYwZjNjOTA2LWFlOWItNDA3Ny1iNWM0LTEzY2VhNWE0YmRkMiJdfSwicnciOnsibnMiOlsiZjBmM2M5MDYtYWU5Yi00MDc3LWI1YzQtMTNjZWE1YTRiZGQyIl19fSwicmlkIjoiNTg4YWMwNDItMDE2My00MTk2LWIxMjAtMWQ5MjI0OTAxYzYwIn0.VCEDjazGmuGnEGClJGk1gcRfvo5OP5SR2FwjZul75t6YU0LdwY8_ZcDmdQDbz4KsUfqsZEqlW4if3oik2zvCBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

