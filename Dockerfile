# Stage 1: Build Frontend
FROM node:18-alpine as builder

WORKDIR /app

# Copy package files
COPY package.json package-lock.json ./

# Install dependencies
RUN npm ci

# Copy frontend source code
COPY src ./src
COPY public ./public
COPY tailwind.config.js postcss.config.js craco.config.js ./

# Build frontend
RUN npm run build

# Stage 2: Python Runtime
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies if needed
# RUN apt-get update && apt-get install -y ...

# Copy backend requirements
COPY requirements.txt .

# Install backend dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend code
COPY main.py .
COPY .env .

# Copy built frontend from builder stage
COPY --from=builder /app/build /app/build

# Set environment variables
ENV PORT=8080

# Command to run the application
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT}"]
