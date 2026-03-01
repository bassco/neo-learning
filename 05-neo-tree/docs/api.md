# API Documentation

## Endpoints

### GET /api/users

Returns a list of all users.

**Response:**
```json
{
  "users": [
    { "id": 1, "name": "Alice", "email": "alice@example.com" },
    { "id": 2, "name": "Bob", "email": "bob@example.com" }
  ]
}
```

### POST /api/users

Create a new user.

**Request body:**
```json
{
  "name": "Charlie",
  "email": "charlie@example.com",
  "role": "editor"
}
```

**Response:** `201 Created`

### GET /api/users/:id

Returns a single user by ID.

### PUT /api/users/:id

Update an existing user.

### DELETE /api/users/:id

Delete a user. Returns `204 No Content`.

---

## Authentication

All endpoints require a Bearer token in the `Authorization` header:

```
Authorization: Bearer <token>
```

Tokens are obtained via `POST /api/auth/login`.

## Rate Limiting

- 100 requests per minute per IP
- 429 status code returned when limit exceeded
- `X-RateLimit-Remaining` header shows remaining requests
