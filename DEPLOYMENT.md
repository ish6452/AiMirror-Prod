# Deployment Guide for AI Mirror of Truth

This guide explains how to deploy your project.
**Important:** You will push your **entire project** (both `frontend` and `backend` folders) to a **single GitHub repository**.
- **Frontend** will be deployed to **GitHub Pages** (hosted from the same repo).
- **Backend** will be deployed to **Railway** (connected to the same repo, but configured to run only the `backend` folder).

## 1. Prerequisites

- A [GitHub](https://github.com/) account.
- A [Railway](https://railway.app/) account (Login with GitHub recommended).
- Git installed on your machine.
- Node.js and npm installed.

## 2. Push to GitHub

Before deploying, ensure your code is on GitHub.
1. Initialize git in your project root (if not already done):
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```
2. Create a new repository on GitHub.
3. Push your code:
   ```bash
   git remote add origin <YOUR_GITHUB_REPO_URL>
   git push -u origin main
   ```

## 3. Frontend Deployment (GitHub Pages)

The frontend is a React application.

### Step 3.1: Verify Configuration
Open `frontend/package.json` and check the `"homepage"` field.
It should look like:
```json
"homepage": "https://<YOUR_GITHUB_USERNAME>.github.io/<YOUR_REPO_NAME>"
```
**Action:** Update this URL to match your actual GitHub username and repository name.

### Step 3.2: Install & Deploy
Open a terminal in the `frontend` directory:
```bash
cd frontend
npm install
npm run deploy
```
This command builds the app and pushes it to a special `gh-pages` branch in your repository.
**Enable Pages:** Go to GitHub Repo > Settings > Pages > Source: `Deploy from a branch` > Select `gh-pages` / root > Save.

---

## 4. Backend Deployment (Railway)

We will deploy the Python FastAPI backend to Railway.

### Step 4.1: Create Project on Railway
1. Log in to [Railway Dashboard](https://railway.app/dashboard).
2. Click **+ New Project** > **Deploy from GitHub repo**.
3. Select your repository (`Ai-mirror-of-truth-ongoing--main`).
4. Click **Deploy Now**.

### Step 4.2: Configure Root Directory (Crucial!)
Railway will try to detect the app in the root, but our app is in `backend/`.
1. Click on the newly created service card.
2. Go to **Settings** > **Build**.
3. Find **Root Directory** and change it to:
   ```
   backend
   ```
4. Railway should automatically detect the change and trigger a redeploy. If not, you might need to manually trigger one.

### Step 4.3: Environment Variables
1. Go to the **Variables** tab in your service.
2. Add the variables from your local `backend/.env` file:
   - `MONGO_URL`: Your MongoDB connection string.
   - `DB_NAME`: Your database name.
   - `PORT`: `8000` (Optional, Railway sets this automatically, but good to have).

### Step 4.4: Generate Domain
1. Go to the **Settings** tab.
2. Under **Networking**, click **Generate Domain**.
3. You will get a URL like `https://ai-mirror-backend-production.up.railway.app`.

---

## 5. Connect Frontend to Backend

Now that the backend is live:
1. Copy the Railway domain (e.g., `https://...up.railway.app`).
2. Update your frontend code to use this URL for API calls.
   - *Note: Since your current code uses `face-api.js` locally, you might not have direct API calls yet. If you do add them later, use this URL.*
3. If you made changes, run `npm run deploy` in the `frontend` folder again.
