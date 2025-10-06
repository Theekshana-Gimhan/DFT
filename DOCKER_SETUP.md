# 🐳 Docker Setup for DTF Background Removal Tool

## Quick Start with Docker

### Option 1: Docker Compose (Recommended)

#### 1. Clone and Setup
```bash
git clone https://github.com/Theekshana-Gimhan/DFT.git
cd DFT
```

#### 2. Create Environment File
Create `.env` file:
```bash
GCP_PROJECT_ID=your-project-id
REMOVEBG_API_KEY=your-removebg-key
```

#### 3. Run with GUI
```bash
# Linux/Mac with GUI support
xhost +local:docker
docker-compose up dtf-background-remover

# Windows (command line only)
docker-compose up dtf-batch-processor
```

### Option 2: Direct Docker Run

#### Build the Image
```bash
docker build -t dtf-bg-remover .
```

#### Run for Batch Processing
```bash
docker run -it --rm \
  -v $(pwd)/input_images:/app/input_images \
  -v $(pwd)/output_images:/app/output_images \
  -v $(pwd)/config:/app/config \
  -e GCP_PROJECT_ID=your-project \
  -e REMOVEBG_API_KEY=your-key \
  dtf-bg-remover python bg_remover_gemini_pro.py --batch
```

#### Run with GUI (Linux/Mac)
```bash
xhost +local:docker
docker run -it --rm \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  -v $(pwd)/input_images:/app/input_images \
  -v $(pwd)/output_images:/app/output_images \
  -e DISPLAY=$DISPLAY \
  --privileged \
  dtf-bg-remover
```

## 📁 Directory Structure

Ensure your local directory has:
```
DFT/
├── input_images/          # Your source images
├── output_images/         # Processed results  
├── config/               # API credentials
│   ├── .env
│   └── gcp-credentials.json
├── Dockerfile
├── docker-compose.yml
└── bg_remover_gemini_pro.py
```

## 🎯 Use Cases

### For DTF Business Owners
- **GUI Mode**: Full interface for design work
- **Batch Mode**: Process large orders automatically
- **Server Mode**: Run on dedicated processing machine

### For Developers/Integrators  
- **API Mode**: Integrate with existing workflows
- **Microservice**: Deploy as part of larger system
- **CI/CD**: Automated processing in pipelines

## ⚙️ Configuration

### Environment Variables
```bash
# Required
GCP_PROJECT_ID=dtf-printing-2024
REMOVEBG_API_KEY=your-api-key

# Optional
DEFAULT_PAPER_SIZE=A4
DEFAULT_DPI=300
DEFAULT_COLOR_MODE=RGB
HEADLESS=true              # For batch processing
MAX_BATCH_SIZE=10          # Limit concurrent processing
```

### Volume Mounts
- `/app/input_images` - Source images to process
- `/app/output_images` - Processed results
- `/app/config` - API keys and settings

## 🔧 Troubleshooting

### GUI Issues
```bash
# Linux: Enable X11 forwarding
xhost +local:docker

# Mac: Install XQuartz
brew install --cask xquartz

# Windows: Use headless mode
docker-compose up dtf-batch-processor
```

### Performance Optimization
```bash
# Allocate more memory
docker run --memory=4g dtf-bg-remover

# Use faster storage
docker run -v /fast-ssd/images:/app/input_images dtf-bg-remover
```

### API Credentials
```bash
# Mount credentials directly
docker run -v ./gcp-credentials.json:/app/config/gcp-credentials.json

# Use environment variables
docker run -e GCP_CREDENTIALS_JSON="$(cat credentials.json)"
```

## 🚀 Production Deployment

### Docker Hub
```bash
# Build and push
docker build -t yourusername/dtf-bg-remover .
docker push yourusername/dtf-bg-remover

# Pull and run anywhere
docker pull yourusername/dtf-bg-remover
docker run yourusername/dtf-bg-remover
```

### Kubernetes
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: dtf-processor
spec:
  replicas: 3
  selector:
    matchLabels:
      app: dtf-processor
  template:
    metadata:
      labels:
        app: dtf-processor
    spec:
      containers:
      - name: dtf-bg-remover
        image: yourusername/dtf-bg-remover
        env:
        - name: GCP_PROJECT_ID
          value: "your-project"
        volumeMounts:
        - name: images
          mountPath: /app/input_images
```

## 📊 Performance Comparison

| Method | Setup Time | User-Friendliness | Performance | Use Case |
|--------|------------|-------------------|-------------|----------|
| **Native Install** | 10-15 min | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | Desktop users |
| **Docker GUI** | 5 min | ⭐⭐⭐ | ⭐⭐⭐ | Technical users |
| **Docker Batch** | 2 min | ⭐⭐ | ⭐⭐⭐⭐⭐ | Automation |

## 🎯 Recommendation

**For DTF Business**: Start with **native installation** for ease of use, then add Docker for:
- Server deployments
- Batch processing
- Integration with other tools
- Team distribution