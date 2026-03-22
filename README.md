# 🚀 Adaptive AI Solver  
### Intelligent Problem Solving using A*, Adaptive A* and Machine Learning

---

## 📌 Overview
The **Adaptive AI Solver** is an intelligent system designed to solve search problems efficiently using classical algorithms like **A\*** and **Adaptive A\***, enhanced with **Machine Learning**.

It demonstrates how AI techniques can improve problem-solving performance by learning from past computations and optimizing future searches.

---

## 🎯 Problem Statement
Traditional search algorithms like A* recompute paths from scratch every time. This leads to inefficiency in dynamic or repeated environments.

👉 This project solves that by:
- Using **Adaptive A\*** to reuse previous search information  
- Integrating **Machine Learning** to predict and optimize performance  

---

## 💡 Key Features
- 🔍 **A\* Algorithm Implementation**
- ⚡ **Adaptive A\* Optimization**
- 🤖 **ML Model for Performance Prediction**
- 📊 Comparison between A\* and Adaptive A\*
- 🌐 Simple Web Interface (Flask-based)

---

## ⚙️ How It Works

### Step 1: Input
User provides a problem (e.g., grid/pathfinding scenario)

### Step 2: A* Execution
- Finds shortest path using heuristic search

### Step 3: Adaptive A*
- Stores learned heuristic values
- Improves future searches

### Step 4: Machine Learning
- Trained model predicts efficiency
- Helps analyze performance differences

---

## 🧠 Algorithms Used

### 🔹 A* Algorithm
- Uses heuristic + cost function  
- Guarantees optimal path  

### 🔹 Adaptive A*
- Updates heuristic values dynamically  
- Reduces computation in repeated searches  

### 🔹 Machine Learning Model
- Trained using generated dataset  
- Predicts performance improvements  

---

## 📊 Project Structure
adaptive-ai-solver/
│── app.py # Flask web app
│── astar.py # A* implementation
│── adaptive_astar.py # Adaptive A* implementation
│── compare.py # Comparison logic
│── train_model.py # ML model training
│── data_generator.py # Dataset generation
│── data.csv # Training data
│── templates/
│ └── index.html # Frontend UI
│── .gitignore # Ignored files
│── README.md # Project documentation

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/Sharunethra/adaptive-ai-solver.git
cd adaptive-ai-solver
```

### 2. Install dependencies
```bash
pip install flask pandas scikit-learn
```

### 3. Train the model (optional)
```bash
python train_model.py
```

### 4. Run the application
```bash
python app.py
```

### 5. Open in browser
http://127.0.0.1:5000/

🌟 Uniqueness of Project
    Combines Search Algorithms + Machine Learning
    Demonstrates learning-based optimization
    Interactive and practical implementation
    Useful for AI education and experimentation
    
🎯 Applications
    Robotics path planning
    Game AI
    Navigation systems
    AI learning platforms

🔮 Future Enhancements
    Add more algorithms (Dijkstra, BFS, Minimax)
    Improve UI with visualizations
    Deploy as a web application
    Real-time dynamic environment support

👩‍💻 Author
Sharunethra R
📧 sharunethra18@gmail.com
🔗 https://www.linkedin.com/in/sharu-nethra-r-18a48b346
