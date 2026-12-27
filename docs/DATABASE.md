# Schema
- users: id PK, email unique, password_hash (argon2), display_name, avatar_url, email_verified, created_at
- sessions: token_hash PK, user_id FK (cascade), expires_at
- email_tokens: token_hash PK, user_id FK (cascade), purpose (verify|reset), expires_at
