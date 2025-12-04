# Deployment Guide for AI Mirror of Truth

This guide explains how to deploy your project to **Railway** as a single service.

The project is configured to build both the Frontend (React) and Backend (FastAPI) together and serve them as one application.

## 1. Prerequisites

- A [GitHub](https://github.com/) account.
- A [Railway](https://railway.app/) account.
- Git installed on your machine.

## 2. Push to GitHub

Ensure your latest code is pushed to GitHub (which we have already done).

## 3. Deploy to Railway

### Step 3.1: Create Project
1. Log in to [Railway Dashboard](https://railway.app/dashboard).
2. Click **+ New Project** > **Deploy from GitHub repo**.
3. Select your repository (`Ai-Mirror-Web`).
4. Click **Deploy Now**.

### Step 3.2: Configure Settings (IMPORTANT)
1. Click on the newly created service card.
2. Go to **Settings** > **Build**.
3. **Root Directory**: Ensure this is empty or set to `/` (Default). **DO NOT** change this to `backend`.
   - *Reason: The build script needs access to both `frontend` and `backend` folders.*

### Step 3.3: Environment Variables
1. Go to the **Variables** tab.
2. Add the following variables (values from your local `backend/.env`):
   - `MONGO_URL`: Your MongoDB connection string.
   - `DB_NAME`: Your database name (e.g., `ai_mirror`).
   - `PORT`: `8000` (Optional, Railway usually handles this, but good to set).

### Step 3.4: Verify Deployment
1. Go to the **Deployments** tab and watch the build logs.
2. Once deployed, go to **Settings** > **Networking** > **Generate Domain**.
3. Visit the generated URL. You should see your React frontend.

## Troubleshooting

- **Build Failed?** Check the logs. If it says "directory not found", check your Root Directory setting.
- **App Crashes?** Check `Deploy Logs`. Missing `MONGO_URL` is a common cause.
