# Production Deployment Guide

This project is optimized for deployment on **Vercel**.

## 1. Database Setup
Since SQLite is not persistent on Vercel, you must use a hosted Postgres database (e.g., **Supabase**, **Neon**, or **Vercel Postgres**).

1. Create a Postgres database.
2. Get the connection string (starting with `postgres://` or `postgresql://`).

## 2. Vercel Configuration
1. Connect your GitHub repository to Vercel.
2. In the Vercel Dashboard, go to **Settings > Environment Variables**.
3. Add the following variables:
   - `GOOGLE_API_KEY`: Your Gemini API Key.
   - `DATABASE_URL`: Your Postgres connection string.
   - `PORT`: `8080` (Default, Vercel handles this but good to have).

## 3. Deployment
- Every push to the `main` branch will automatically trigger a build and deployment.
- The **GitHub Actions** pipeline will verify the build and dependencies before deployment.

## 4. Local Development (Production Mode)
To test the production setup locally with a Postgres DB:
1. Install a local Postgres or use a remote one.
2. Update your `.env` with:
   ```
   DATABASE_URL=postgresql+asyncpg://user:pass@localhost:5432/dbname
   ```
3. Run `python main.py` in the `backend` folder.
