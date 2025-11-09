#!/bin/bash

echo "🚀 Starting Business Intelligence Dashboard..."
echo ""
echo "Dashboard will be available at: http://localhost:8503"
echo ""

# Run Streamlit with explicit settings
python3 -m streamlit run app.py \
  --server.port=8503 \
  --server.address=localhost \
  --server.headless=true \
  --browser.serverAddress=localhost \
  --browser.gatherUsageStats=false \
  --server.enableCORS=false \
  --server.enableXsrfProtection=false

