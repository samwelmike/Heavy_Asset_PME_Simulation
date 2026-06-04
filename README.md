## Real-Time Predictive Maintenance: Zero-Latency Asset Safety Automation

## 📌 Project Overview
In high-stakes heavy industrial operations like open-pit mining, a 10-second latency in sensor data processing is the difference between a normal shift and a multi-million dollar catastrophic failure. 

This repository simulates a real-time safety automation pipeline for a **Caterpillar 797 Haul Truck** engine monitoring system. It demonstrates how low-level memory management—specifically comparing **Pass by Value** and **Pass by Reference** mechanics in data pipelines—directly impacts physical asset health, thermal runway protection, and operational safety (aligned with ISO 45001 principles).

---

## ⚡ The Core Problem: Mechanical vs. Computational Failure
Most predictive maintenance failures are not mechanical; they are computational delays hiding in the data pipeline. 

When monitoring heavy machinery operating under extreme loads, if an engine temperature spikes past the critical safety threshold, the automation system must trigger an emergency shutdown instantaneously to prevent structural engine damage or fire.

### 📊 Architectural Comparison & Simulation Results

| Metric | ❌ Pass by Value Pipeline | ✅ Pass by Reference Pipeline |
| :--- | :--- | :--- |
| **Memory Allocation** | Creates a full copy of telemetry data structure | Interacts directly with the live memory address |
| **Data Overhead** | High (introduces memory copy latency) | Zero (real-time direct access) |
| **Alert Latency** | ~800ms to 10s delay (Fatal lag) | 0 ms (Instantaneous action) |
| **Asset Outcome** | **FAILED** (Catastrophic Engine Fire) | **SAFE** (Emergency Shutdown Triggered) |

---

## 🛠️ Simulation Logic

### 1. Pass by Value (The Nightmare Scenario)
When telemetry data is passed by value, the system duplicates the data framework. The evaluation script operates on an isolated copy in the buffer memory, leaving the actual truck's active live-state unmonitored during processing loops. The alert triggers too late.

### 2. Pass by Reference (Zero-Latency System)
By utilizing a direct memory pointer (reference alignment), the evaluation script acts on the live data pipeline instantly. The microsecond the temperature threshold is breached, the shutdown protocol initiates.

---

## 💻 How to Run the Project

### Prerequisites
* Python 3.x Installed
* Anaconda Environment (Recommended for data package management)

### Execution
Clone the repository and run the main simulation script inside your configured VS Code terminal or Anaconda Prompt:

```bash
git clone [https://github.com/YOUR_USERNAME/Predictive-Maintenance-Latency-Simulation.git](https://github.com/YOUR_USERNAME/Predictive-Maintenance-Latency-Simulation.git)
cd Predictive-Maintenance-Latency-Simulation
python PME_DEMO.py
Real-Time Predictive Maintenance: Zero-Latency Asset Safety Automation

## 📌 Project Overview
In high-stakes heavy industrial operations like open-pit mining, a 10-second latency in sensor data processing is the difference between a normal shift and a multi-million dollar catastrophic failure. 

This repository simulates a real-time safety automation pipeline for a **Caterpillar 797 Haul Truck** engine monitoring system. It demonstrates how low-level memory management—specifically comparing **Pass by Value** and **Pass by Reference** mechanics in data pipelines—directly impacts physical asset health, thermal runway protection, and operational safety (aligned with ISO 45001 principles).

---

## ⚡ The Core Problem: Mechanical vs. Computational Failure
Most predictive maintenance failures are not mechanical; they are computational delays hiding in the data pipeline. 

When monitoring heavy machinery operating under extreme loads, if an engine temperature spikes past the critical safety threshold, the automation system must trigger an emergency shutdown instantaneously to prevent structural engine damage or fire.

### 📊 Architectural Comparison & Simulation Results

| Metric | ❌ Pass by Value Pipeline | ✅ Pass by Reference Pipeline |
| :--- | :--- | :--- |
| **Memory Allocation** | Creates a full copy of telemetry data structure | Interacts directly with the live memory address |
| **Data Overhead** | High (introduces memory copy latency) | Zero (real-time direct access) |
| **Alert Latency** | ~800ms to 10s delay (Fatal lag) | 0 ms (Instantaneous action) |
| **Asset Outcome** | **FAILED** (Catastrophic Engine Fire) | **SAFE** (Emergency Shutdown Triggered) |

---

## 🛠️ Simulation Logic

### 1. Pass by Value (The Nightmare Scenario)
When telemetry data is passed by value, the system duplicates the data framework. The evaluation script operates on an isolated copy in the buffer memory, leaving the actual truck's active live-state unmonitored during processing loops. The alert triggers too late.

### 2. Pass by Reference (Zero-Latency System)
By utilizing a direct memory pointer (reference alignment), the evaluation script acts on the live data pipeline instantly. The microsecond the temperature threshold is breached, the shutdown protocol initiates.

---

## 💻 How to Run the Project

### Prerequisites
* Python 3.x Installed
* Anaconda Environment (Recommended for data package management)

### Execution
Clone the repository and run the main simulation script inside your configured VS Code terminal or Anaconda Prompt:

```bash
git clone [https://github.com/YOUR_USERNAME/Predictive-Maintenance-Latency-Simulation.git](https://github.com/YOUR_USERNAME/Predictive-Maintenance-Latency-Simulation.git)
cd Predictive-Maintenance-Latency-Simulation
python PME_DEMO.py
