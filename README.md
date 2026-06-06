# 🗺️ Intelligent Route Planner Using Graph Algorithms

## 📌 Project Overview

The **Intelligent Route Planner** is a Data Structures and Algorithms (DSA) project that finds the most efficient route between locations using graph-based shortest path algorithms.

The project models a city as a weighted graph where:

* Locations are represented as **Nodes (Vertices)**
* Roads are represented as **Edges**
* Distance acts as the **Edge Weight**

The system applies graph traversal and shortest path algorithms to determine the optimal route between a source and destination.

This project demonstrates the practical application of Graph Theory in navigation systems, logistics platforms, ride-sharing services, and route optimization software.

---

## 🎯 Problem Statement

Finding the shortest and most efficient route between locations is a fundamental challenge in transportation and logistics.

Traditional route planning becomes inefficient as the number of locations increases.

This project solves that problem by:

* Creating a weighted graph of locations
* Applying graph algorithms
* Finding optimized routes
* Calculating total travel distance
* Comparing different search techniques

---

## 🚀 Features

### Core Features

✅ Graph Data Structure using Adjacency List

✅ BFS (Breadth First Search)

✅ DFS (Depth First Search)

✅ Dijkstra's Shortest Path Algorithm

✅ A* Search Algorithm

✅ Priority Queue (Min Heap)

✅ Route Reconstruction

✅ Route Analytics

✅ Traffic Simulation

✅ Route History Tracking

✅ Downloadable Route Report

✅ Graph Visualization using NetworkX

✅ Interactive Streamlit Dashboard

---

## 🧠 DSA Concepts Used

### Graphs

Represents the city map as nodes and edges.

### Adjacency List

Efficient graph storage structure.

### BFS (Breadth First Search)

Used for graph traversal.

Time Complexity:

O(V + E)

### DFS (Depth First Search)

Used for deep graph exploration.

Time Complexity:

O(V + E)

### Dijkstra Algorithm

Finds the shortest path in a weighted graph.

Time Complexity:

O((V + E) log V)

### A* Search Algorithm

Uses heuristics to optimize shortest path finding.

Formula:

f(n) = g(n) + h(n)

Where:

* g(n) = Actual Cost
* h(n) = Heuristic Cost

---

## 🏗️ Project Architecture

```text
User Input
     │
     ▼
Streamlit Dashboard
     │
     ▼
Graph Creation
     │
     ▼
Adjacency List Storage
     │
     ▼
Graph Algorithms
(BFS / DFS / Dijkstra / A*)
     │
     ▼
Shortest Route Calculation
     │
     ▼
Analytics & Visualization
     │
     ▼
Route Summary Report
```

---

## 📂 Project Structure

```text
Intelligent-Route-Planner-Graph-Algorithms/
│
├── app.py
├── requirements.txt
├── README.md
│
├── outputs/
│   └── route_report.txt
│
├── images/
│   ├── dashboard.png
│   ├── graph.png
│   └── route_output.png
│
└── screenshots/
    ├── bfs_output.png
    ├── dfs_output.png
    ├── shortest_path.png
    └── analytics.png
```

---

## ⚙️ Installation

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Requirements

```text
streamlit
networkx
matplotlib
pandas
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

## 📊 Sample Dataset

Locations used in the project:

* Connaught Place
* India Gate
* Karol Bagh
* AIIMS
* Rajiv Chowk
* New Delhi Railway Station
* Airport

Example Route:

```text
Source: Connaught Place

Destination: Airport

Route:

Connaught Place
→ India Gate
→ Rajiv Chowk
→ New Delhi Railway Station
→ Airport

Distance: 14 km
```

---

## 📈 Dashboard Features

### Route Planner

* Select Source
* Select Destination
* Choose Algorithm
* Choose Traffic Level

### Algorithm Comparison

* BFS
* DFS
* Dijkstra
* A*

### Route Analytics

Displays:

* Total Locations
* Total Roads
* Distance
* Execution Time
* Algorithm Used

### Route History

Stores previous route searches during the session.

### Route Report Download

Generate and download route reports.

---

## 🗺️ Graph Visualization

The project visualizes the city network using NetworkX and Matplotlib.

Visualization includes:

* Nodes (Locations)
* Edges (Roads)
* Edge Weights (Distance)

---

## 🚦 Traffic Simulation

Users can simulate:

* Normal Traffic
* Medium Traffic
* Heavy Traffic

The route distance adjusts dynamically based on traffic conditions.

---

## 📋 Sample Output

```text
Recommended Route

Connaught Place
→ India Gate
→ Rajiv Chowk
→ New Delhi Railway Station
→ Airport

Distance: 14.00 km

Algorithm: Dijkstra

Execution Time: 0.000018 sec
```

---

## 🌍 Real World Applications

### Navigation Systems

* Google Maps
* Apple Maps

### Ride Sharing

* Uber
* Ola

### Food Delivery

* Swiggy
* Zomato

### Logistics

* DHL
* FedEx
* Delhivery
* Amazon Logistics

### Smart Transportation

* Route Optimization
* Fleet Management
* Traffic Analysis

---

## 🎓 Learning Outcomes

Through this project I learned:

* Graph Data Structures
* Adjacency List Representation
* BFS Traversal
* DFS Traversal
* Dijkstra's Algorithm
* A* Search Algorithm
* Priority Queues
* Route Optimization
* Data Visualization
* Streamlit Application Development
* GitHub Project Management

---

## 🔮 Future Enhancements

* Real Map Integration (Folium)
* Google Maps API Integration
* Live Traffic Data
* Multiple Route Comparison
* Fuel Consumption Prediction
* Cost Optimization
* CSV Dataset Upload
* PDF Report Generation
* Dark Theme Dashboard
* Docker Deployment

---

## 🔗 Live Demo

https://intelligent-route-planner-kzujbtdk5q9cjs4bmwfjlh.streamlit.app/

## 👩‍💻 Author

**Yashika Aggarwal**

DSA | Python | Software Development | Graph Algorithms | Route Optimization

---

## ⭐ If you found this project useful

Please consider giving the repository a star ⭐
