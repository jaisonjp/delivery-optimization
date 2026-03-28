# 📦 Delivery Optimization System

## 📌 Problem

This project assigns deliveries to 3 agents based on priority and distance, while balancing total workload.

---

## 🧠 Approach

* Read data from CSV
* Convert priority (High, Medium, Low) into numeric values
* Sort by priority and distance
* Assign each delivery to the agent with the least total distance (greedy method)

---

## 📊 Dataset

The dataset includes:

* LocationID
* Distance
* Priority

The structure was inspired by logistics datasets from Kaggle and simplified for this problem.

---

## ⚙️ Tools Used

* Python
* Pandas

---

## Project Structure
delivery_optimization/ 
│ 
├── main.py 
├── README.md 
│ 
├── data/ 
│ └── deliveries.csv 
│ 
├── output/ 
│ └── delivery_plan.csv


## 📈 Output

* Displays delivery plan in console
* Saves results to: `output/delivery_plan.csv`

---

## 🚀 Run

```
pip install pandas
python main.py
```

---

## ✅ Conclusion

This project demonstrates a simple and effective way to distribute deliveries while maintaining balance between agents.
