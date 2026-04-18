# INTEGRAL_COMPUTE - CPU Usage Area Calculator

A high-fidelity numerical methods engine that calculates exact computing resource consumption over time by integrating CPU usage. It bypasses naive averages by applying robust mathematical methods (Trapezoidal Rule and Simpson's 1/3 Rule) directly to live system telemetry or synthetic data bursts.

## 🚀 Key Features

- **Live Telemetry Engine:** Leverages `psutil` natively in a FastAPI async loop to poll precise system CPU spikes with hardware-level accuracy.
- **Advanced Integration Analysis:** Directly visualizes the mathematical flaw in "Average Usage" metrics by continuously contrasting them against Riemann-Sum estimations (Trapezoidal & Simpson's 1/3).
- **Zero-Latency Dashboard:** Features a decoupled static HTML/Tailwind frontend running on vanilla Javascript and hardware-accelerated Motion One physics.
- **Production-Ready Fast API:** Uses stateless Pydantic models for lightning-fast numerical processing in Python 3.11.

## 🧮 How the Math Works

To find exactly how much "compute power" an operation costs, you measure CPU Percentage against Time to determine the **Area Under the Curve (AUC)**.
1. **Simple Average:** Flawed. It assumes CPU utilization behaves as a flat, constant linear block.
2. **Trapezoidal Rule:** Connects telemetry points via straight angular lines, summing geometric trapezoids. Highly accurate for linear changes, but CPU usage is rarely linear.
3. **Simpson's 1/3 Rule:** Fits a true parabolic curve (quadratic equation) across every 3 points. Captures the extreme curvature of sudden computing bursts flawlessly.

## 💻 Tech Stack

- **Backend:** FastAPI, Uvicorn, Python 3.11, Pydantic, NumPy, psutil
- **Frontend:** HTML5, Tailwind CSS, Motion One (Framer Motion JS)

## 🛠️ Run Locally (Native)

1. **Clone & Virtual Environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Engine:**
   ```bash
   python main.py
   ```
   > The dashboard is securely served on `http://localhost:8502/`

## 🐳 Run via Docker (Production)

Deploying to AWS Elastic Beanstalk, Render, or Railway is streamlined via the included Dockerfile.

1. **Build image:**
   ```bash
   docker build -t integral-compute .
   ```

2. **Run container:**
   ```bash
   docker run -p 8502:8502 integral-compute
   ```

## 📡 API Endpoints

The core integration engine is exposed as a stateless microservice:

- `GET /api/cpu` - Instantaneous CPU % grab.
- `GET /api/synthetic?points={int}` - Output an array of mathematically generated CPU stress spikes.
- `POST /api/integrate` - Submit raw data point arrays (`y_data`) & interval length (`h`) to trigger the numerical solver block. Returns Trap, Simpson, and Average sums.

> **Note:** Simpson's 1/3 Rule mathematically strictly requires an *even* number of intervals (which equates to an *odd* number of data points). The API defaults to processing exactly 21 points for standard streaming telemetry.
