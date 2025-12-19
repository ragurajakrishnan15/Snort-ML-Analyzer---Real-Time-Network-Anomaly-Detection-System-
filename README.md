# Snort ML Analyzer - Real-Time Network Anomaly Detection System

A comprehensive real-time network security monitoring dashboard that combines Snort IDS logs with machine learning to detect network anomalies and potential threats. This system processes live network traffic data through six different unsupervised ML models to provide multi-perspective anomaly detection.

## 🚀 Key Features

- **Real-time Analysis:** Continuously monitors and analyzes network traffic logs with configurable refresh intervals
- **Multi-Model Detection:** Leverages 6 machine learning algorithms for robust anomaly detection:
  - Local Outlier Factor (LOF)
  - One-Class SVM
  - Isolation Forest
  - K-Means Clustering
  - Gaussian Mixture Model
  - Elliptic Envelope
- **Interactive Dashboard:** Streamlit-based web interface for live visualization
- **52 Network Features:** Analyzes comprehensive traffic characteristics including flow duration, packet statistics, IAT metrics, flag counts, and more
- **Automated Preprocessing:** Standardized feature scaling and data normalization

## 📋 Use Cases

- Network intrusion detection
- Real-time threat monitoring
- Anomalous behavior identification
- Security operations center (SOC) monitoring
- Network traffic analysis

## 🛠️ Tech Stack

- **Python 3.13**
- **Streamlit** - Web dashboard
- **Scikit-learn** - Machine learning models
- **Pandas** - Data processing
- **Joblib** - Model persistence

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/ragurajakrishnan15/Snort-ML-Analyzer---Real-Time-Network-Anomaly-Detection-System-.git
cd Snort-ML-Analyzer---Real-Time-Network-Anomaly-Detection-System-
```

2. Create and activate virtual environment:
```bash
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On Linux/Mac:
source .venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Train the models (first time only):
```bash
python retrain_models.py
```

## 🚀 Usage

1. Start the Streamlit dashboard:
```bash
streamlit run app.py
```

2. Open your browser and navigate to:
   - Local: http://localhost:8501
   - Network: http://your-ip:8501

3. The dashboard will automatically refresh and display anomaly detection results from all six models.

## 📁 Project Structure

```
snort-ml-analyzer-with-models/
├── app.py                          # Main Streamlit dashboard
├── utils.py                        # Preprocessing utilities
├── retrain_models.py              # Model training script
├── requirements.txt               # Python dependencies
├── sample_training_data.csv       # Training dataset
├── live_logs/
│   └── snort_live.csv            # Live network logs
└── models/
    ├── lof_model.pkl
    ├── ocsvm_model.pkl
    ├── isolation_forest_model.pkl
    ├── kmeans_model.pkl
    ├── gmm_model.pkl
    └── elliptic_model.pkl
```

## 🔧 Configuration

- **Refresh Interval:** Adjustable via the sidebar slider (1-10 seconds)
- **Log Path:** Modify `log_path` in `app.py` to point to your Snort log file
- **Feature Columns:** Customize in `utils.py` based on your network data

## 📊 Network Features Analyzed

The system analyzes 52 features including:
- Destination Port
- Flow Duration & Bytes/s
- Packet statistics (Fwd/Bwd)
- Inter-arrival Time (IAT) metrics
- Header lengths
- TCP Flags
- Window sizes
- Active/Idle times

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

**Raguraja Krishnan**

## 🙏 Acknowledgments

- Snort IDS for network traffic monitoring
- Scikit-learn for machine learning algorithms
- Streamlit for the interactive dashboard
