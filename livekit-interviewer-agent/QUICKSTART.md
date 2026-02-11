# Quick Start Guide 🚀

Get up and running with the LiveKit Interview Agent in 5 minutes!

## Prerequisites

- Python 3.8 or later
- API keys (see below)

## Step 1: Get API Keys

### LiveKit (Free)
1. Go to https://cloud.livekit.io/
2. Sign up and create a project
3. Copy your **API Key**, **API Secret**, and **WebSocket URL**

### Cerebras (Free tier available)
1. Go to https://inference.cerebras.ai/
2. Sign up for an account
3. Copy your **API Key**

### Deepgram (Free $200 credit)
1. Go to https://console.deepgram.com/
2. Sign up for an account
3. Copy your **API Key**

## Step 2: Setup

### Option A: Automatic Setup (Linux/Mac)

```bash
chmod +x setup.sh
./setup.sh
```

### Option B: Manual Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env
```

## Step 3: Configure

Edit `.env` file with your API keys:

```env
LIVEKIT_API_KEY=your_key_here
LIVEKIT_API_SECRET=your_secret_here
LIVEKIT_URL=wss://your-project.livekit.cloud
CEREBRAS_API_KEY=your_key_here
DEEPGRAM_API_KEY=your_key_here
```

## Step 4: Run

```bash
# Activate virtual environment (if not already active)
source venv/bin/activate

# Run the agent
python livekit_interviewer.py
```

## Step 5: Connect

1. The agent will start and wait for connections
2. Open the LiveKit room URL provided in the console
3. Allow microphone access when prompted
4. Start talking with your AI interviewer!

## Optional: Job-Specific Interview

To practice for a specific job:

```bash
export JOB_URL="https://example.com/job-posting"
python livekit_interviewer.py
```

Or add to `.env`:
```env
JOB_URL=https://example.com/job-posting
```

## Troubleshooting

### "API key missing" error
- Check that `.env` file exists and contains all keys
- Make sure there are no quotes around the values in `.env`

### Can't hear the agent
- Check your speaker volume
- Verify Deepgram API key is correct
- Make sure you're connected to the LiveKit room

### Agent can't hear you
- Check microphone permissions in your browser
- Verify microphone is working in other applications
- Check Deepgram API key

### Connection failed
- Verify your LiveKit URL is correct (should start with `wss://`)
- Check that API key and secret match your LiveKit project
- Ensure you have internet connectivity

## What's Next?

- Read the full [README.md](README.md) for detailed documentation
- Customize the interview questions in `livekit_interviewer.py`
- Try different Cerebras models for varied interview styles
- Experiment with different TTS voices

## Support

Need help? 
- Check the [README.md](README.md)
- Visit [LiveKit Discord](https://discord.gg/livekit)
- Open an issue on GitHub

Happy interviewing! 🎉
