# 🚦 Salem Five Roads - Live AI Traffic Optimization
**A Meta OpenEnv Challenge Submission**

### **Environment Overview & Motivation**
The "Salem Five Roads" environment is a digital twin of a complex 5-way intersection. Real-world traffic management is a high-stakes task performed by humans to prevent gridlock and ensure safety. This environment challenges AI Agents to make tactical signaling decisions based on live sensor data.

### **Action & Observation Spaces**
- **Observation Space:** A `List[int]` representing the number of vehicles waiting at each of the 5 roads.
- **Action Space:** An `int` (0-4) representing which road is granted a "Green Light" phase to clear traffic.

### **Task Descriptions**
Based on Functional Requirement #3, this environment supports three difficulty levels:
1. **Easy (Traffic Clearance):** Initial queues are low (2-10 cars). Objective: Reduce total wait time.
2. **Medium (Peak Hour):** Arrival rate is increased. Objective: Clear 150 cars without any road exceeding capacity.
3. **Hard (Emergency Simulation):** Random surges in specific lanes. Objective: Prioritize high-volume lanes while maintaining flow.

### **Programmatic Grader**
The environment uses a deterministic grader that outputs a score between **0.0 and 1.0**. 
- **Score = 1.0:** Intersection is completely clear.
- **Score = 0.0:** Intersection is at maximum capacity (50+ total cars).

### **Setup & Usage Instructions**
1. **Containerized Run:**
   - `docker build -t salem-traffic .`
   - `docker run -p 7860:7860 salem-traffic`
2. **Running Inference:**
   - Set your API key: `export HF_TOKEN="your_key"`
   - Run: `python inference.py`

### **Baseline Performance**
Using **Meta Llama 3.1 (8B)**, the agent consistently achieves an average reward of **0.85 - 0.95** by identifying and clearing the most congested roads in real-time.