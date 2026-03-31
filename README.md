# 🔴 MANUAL SETUP & DEPLOYMENT STEPS

This guide explains how to set up the Fake Instagram Profile Detection system locally and deploy each component to production.

## 1. Python ML Service

### Local Setup
1. Open a terminal and navigate to the `ml-service` directory.
2. Create an virtual environment (optional but recommended): `python -m venv venv` and activate it.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Train the Machine Learning model. This will generate the `model/fake_profile_model.pkl` file used by the API:
   ```bash
   python train_model.py
   ```
5. Run the Flask backend locally on port 5000:
   ```bash
   python app.py
   ```

### Deployment (Render)
1. Go to [Render](https://render.com) and create a new **Web Service**.
2. Connect your GitHub repository and select the `ml-service` directory as the Root Directory.
3. Choose the `Python` runtime.
4. Set Build Command to: `pip install -r requirements.txt && python train_model.py`
5. Set Start Command to: `gunicorn app:app --bind 0.0.0.0:$PORT --timeout 120`
6. Add Environment Variables:
   - `USE_MOCK` = `true` (Set to false if you are providing Instagram credentials)
   - `PYTHON_VERSION` = `3.11.0`
   - `ALLOWED_ORIGINS` = `your-spring-boot-domain.onrender.com`

---

## 2. Spring Boot Backend

### Local Setup
1. Ensure Java 17 and Maven are installed.
2. Open a terminal and navigate to the `backend` directory.
3. Run the Spring Boot application:
   ```bash
   mvn spring-boot:run
   ```
   The backend will start on port 8080. It will attempt to forward `/api/analyze` requests to the Python service running on `http://localhost:5000`.

### Deployment (Render)
1. Go to [Render](https://render.com) and create a new **Web Service**.
2. Connect your GitHub repository and select the `backend` directory as the Root Directory.
3. Choose the `Docker` runtime (Render will automatically detect the `Dockerfile` inside `backend`).
4. Add Environment Variables:
   - `PYTHON_SERVICE_URL` = `https://your-python-service.onrender.com` (The URL generated in Step 1)
   - `ALLOWED_ORIGINS` = `https://your-react-frontend.vercel.app` (The URL of your Vercel frontend)

---

## 3. React Frontend

### Local Setup
1. Ensure Node.js is installed.
2. Open a terminal and navigate to the `frontend` directory.
3. Install dependencies:
   ```bash
   npm install
   ```
4. Start the Vite development server:
   ```bash
   npm run dev
   ```
5. The frontend will be available at `http://localhost:5173`. In development, it uses an empty `VITE_API_URL` environment variable, relying on Vite's built-in proxy (configured in `vite.config.js`) to route requests from `/api` to the backend.

### Deployment (Vercel)
1. Go to [Vercel](https://vercel.com) and create a new project.
2. Connect your GitHub repository and import the `frontend` folder.
3. The framework preset should automatically be detected as `Vite`.
4. Add Environment Variable:
   - `VITE_API_URL` = `https://your-spring-boot-backend.onrender.com` (The URL generated in Step 2)
5. Deploy the application.

---

## 4. Environment Variables Summary

### Python Service (.env or Render Settings)
*   **`PORT`**: Automatically set by Render (e.g., `5000`).
*   **`USE_MOCK`**: Set to `true` to use simulated data, or `false` to attempt real scraping.
*   **`INSTA_USERNAME`** (Optional): Instagram login username for `instaloader` if `USE_MOCK=false`.
*   **`INSTA_PASSWORD`** (Optional): Instagram login password.
*   **`ALLOWED_ORIGINS`**: The URL of your Spring Boot backend to allow CORS requests.

### Spring Boot Backend (Render Settings)
*   **`PORT`**: Automatically set by Render (e.g., `8080`).
*   **`PYTHON_SERVICE_URL`**: The complete production URL of your Python ML Web Service.
*   **`ALLOWED_ORIGINS`**: The complete production URL of your React frontend (e.g., Vercel domain).

### React Frontend (.env or Vercel Settings)
*   **`VITE_API_URL`**: The complete production URL of your Spring Boot Backend API. In local dev, leave it empty or undefined so that the Vite proxy handles API paths.

---

## 5. CORS Fix

CORS issues are common when separating the frontend and backend onto different domains like Vercel and Render.

*   **Spring Boot -> Frontend:** Ensure the `ALLOWED_ORIGINS` environment variable in your Spring Boot application matches the Vercel URL *exactly*, with no trailing slash (`/`).
*   **Python -> Spring Boot:** Ensure the `ALLOWED_ORIGINS` environment variable in your Python application matches the Spring Boot Render URL *exactly*.
*   If you face local CORS issues when hitting the frontend at `http://localhost:5173`, ensure that the `application.properties` configuration (`allowed.origins=${ALLOWED_ORIGINS:http://localhost:5173,http://localhost:3000}`) allows your local server port.

---

## 6. Common Issues

### 1. Instagram Blocking Requests
Instagram aggressively protects its data. Repeated requests from the same IP address unauthenticated will result in blocks or login redirects.
*   **Fix:** Use `USE_MOCK=true` during development.

### 2. Instaloader Login Requirement
If `USE_MOCK=false`, `instaloader` will likely fail without credentials for private accounts or due to rate limits.
*   **Fix:** Provide a dedicated (preferably non-personal) Instagram account credentials via `INSTA_USERNAME` and `INSTA_PASSWORD` environment variables in the Python service. Note that extensive scraping may get the account suspended.

### 3. Application Routing and API Prefixes
The Spring Boot backend listens on `/api/analyze` and proxies requests to the Python service at `/analyze`. Ensure your frontend Vercel environment variable `VITE_API_URL` contains the domain base (without `/api` at the end).

### 4. Render Port Binding
Render provides its own `PORT` environment variable to Docker containers and Python services. Hardcoding port 5000 or 8080 will cause deployment failures on Render. The server code for Spring Boot and Python dynamically reads `os.environ.get("PORT")` or uses Spring's `server.port=${PORT:8080}` to support this constraint.
