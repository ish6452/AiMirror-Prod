# 🎭 AI Mirror of Truth

A real-time AI-powered emotional reflection system that uses your webcam to detect facial expressions and provide instant motivational feedback.

## 🚀 Features

- 🎥 **Real-time face detection**
- 😃 **Emotion recognition** (happy, sad, angry, surprised, fearful, disgusted, neutral)
- 💡 **Motivational suggestions** based on emotion
- 🎨 **Modern UI** with gradient overlays
- ⚡ **Fullstack Architecture**

## 🛠️ Technologies Used

### Frontend
- **React** (Create React App / Craco)
- **face-api.js** (TensorFlow.js)
- **Tailwind CSS** & **Radix UI**

### Backend
- **Python**
- **FastAPI**
- **MongoDB** (Motor for async access)

## 🏃‍♂️ How to Run

### Prerequisites
- **Node.js** & **Yarn/NPM**
- **Python 3.8+**
- **MongoDB** running locally or a cloud URI

### 1. Backend Setup
Navigate to the `backend` directory:
```bash
cd backend
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Start the server:
```bash
uvicorn server:app --reload
```
The backend will start at `http://127.0.0.1:8000`.

### 2. Frontend Setup
Open a new terminal and navigate to the `frontend` directory:
```bash
cd frontend
```

Install dependencies:
```bash
npm install --legacy-peer-deps
```

Start the development server:
```bash
npm start
```
The application will open at `http://localhost:3000`.

## 📝 Configuration
Ensure your `backend/.env` file contains the correct MongoDB connection details:
```env
MONGO_URL=mongodb://localhost:27017
DB_NAME=your_db_name
```
