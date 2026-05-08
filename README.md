# Feishu Bot (飞书机器人)

Connect Feishu to mimo API via a simple Python webhook service.

## Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set environment variables (or edit config.py directly)
```bash
export FEISHU_APP_ID=your_app_id
export FEISHU_APP_SECRET=your_app_secret
export MIMO_API_KEY=your_api_key
```

### 3. Run locally
```bash
python app.py
```
The server starts at http://localhost:8080

### 4. Expose to internet (for Feishu webhook)
Use ngrok for testing:
```bash
ngrok http 8080
```
Copy the https URL (e.g. https://xxx.ngrok.io/webhook) and paste it into Feishu event subscription config.

### 5. Configure Feishu
1. Go to Feishu Open Platform > your app > Event & Callback
2. Set Request URL to: https://your-domain.com/webhook
3. Add event: im.message.receive_v1
4. Save and verify

## Deploy to Production

### Option A: Render (free tier)
1. Push this repo to GitHub
2. Go to render.com > New Web Service > connect repo
3. Build: pip install -r requirements.txt
4. Start: gunicorn app:app --bind 0.0.0.0:$PORT --timeout 120
5. Set environment variables in Render dashboard
6. Copy the service URL + /webhook to Feishu

### Option B: Railway
1. Go to railway.app > New Project > deploy from GitHub
2. Set environment variables
3. Railway auto-detects Procfile
4. Copy the service URL + /webhook to Feishu

## Usage
1. Open Feishu, find your bot
2. Send any text message
3. Bot replies with AI response
