# Q4 – Redis Stateful Caching (Vercel)

Endpoints: `POST /hit/{key}` · `GET /count/{key}` · `GET /healthz` · `GET /work`

## Deploy Steps

### 1. Upstash Redis (free)
1. Go to [console.upstash.com](https://console.upstash.com) → Create Database
2. Copy the **Redis URL** (starts with `rediss://`)

### 2. Vercel Environment Variables
In your Vercel project → **Settings → Environment Variables**, add:

| Key | Value |
|-----|-------|
| `EMAIL` | your IITM email |
| `REDIS_URL` | `rediss://:password@endpoint:port` |

### 3. Submission
Submit the **base URL**: `https://your-app.vercel.app`
