# LiveKit Interview Practice Agent 🎙️

A voice-powered AI interviewer that helps you prepare for job interviews using Cerebras LLM and LiveKit voice agents.

## Features

- 🗣️ **Natural voice conversations** using advanced STT and TTS
- 🧠 **Powered by Cerebras LLM** for ultra-fast responses
- 📋 **Job-specific interviews** - customize based on actual job postings
- 💬 **Real-time feedback** on your interview responses
- ⚡ **Low latency** for natural conversation flow

## Architecture

The agent uses the following components:

- **STT (Speech-to-Text)**: Deepgram Nova-3
- **LLM (Language Model)**: Cerebras Llama 3.3 70B
- **TTS (Text-to-Speech)**: Deepgram Aura-2
- **VAD (Voice Activity Detection)**: Silero
- **Transport**: LiveKit

## Prerequisites

You'll need API keys from the following services:

1. **LiveKit** - [Get started here](https://cloud.livekit.io/)
   - Sign up for a free account
   - Create a project
   - Get your API Key, API Secret, and WebSocket URL

2. **Cerebras** - [Get started here](https://inference.cerebras.ai/)
   - Sign up for an account
   - Get your API key from the dashboard

3. **Deepgram** - [Get started here](https://console.deepgram.com/)
   - Sign up for a free account
   - Get your API key

## Installation

### 1. Clone or download this repository

```bash
git clone https://github.com/yourusername/livekit-interviewer.git
cd livekit-interviewer
```

### 2. Create a virtual environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
LIVEKIT_API_KEY=your_actual_api_key
LIVEKIT_API_SECRET=your_actual_api_secret
LIVEKIT_URL=wss://your-project.livekit.cloud
CEREBRAS_API_KEY=your_actual_cerebras_key
DEEPGRAM_API_KEY=your_actual_deepgram_key
```

## Usage

### Basic Usage (General Interview)

Run the agent without any specific job details:

```bash
python livekit_interviewer.py
```

### Job-Specific Interview

To customize the interview based on a specific job posting, set the `JOB_URL` environment variable:

```bash
export JOB_URL="https://example.com/job-posting-url"
python livekit_interviewer.py
```

Or add it to your `.env` file:

```env
JOB_URL=https://example.com/job-posting-url
```

The agent will:
1. Fetch the job posting
2. Extract key details (title, company, requirements, skills)
3. Conduct an interview tailored to that specific role

### Running in Development Mode

```bash
python livekit_interviewer.py dev
```

## How It Works

1. **Initialization**: The agent connects to LiveKit and initializes the voice pipeline
2. **Greeting**: The AI interviewer greets you and explains the interview process
3. **Interview Loop**: 
   - You speak your answer
   - The agent listens (STT converts speech to text)
   - Cerebras LLM processes your response and generates feedback or the next question
   - The response is converted to speech (TTS) and played back to you
4. **Continuous Loop**: The interview continues until you end the session

## Customization

### Changing the LLM Model

Edit `livekit_interviewer.py` and modify the model parameter:

```python
llm=openai.LLM.with_cerebras(
    model="llama3.3-70b",  # Change this
    temperature=0.7,
)
```

Available Cerebras models:
- `llama3.3-70b`
- `llama3.1-8b`
- `llama3.1-70b`

### Changing Voice Settings

Modify the TTS model:

```python
tts=deepgram.TTS(model="aura-2-thalia-en"),  # Female voice
```

Other Deepgram voices:
- `aura-2-arcas-en` (Male)
- `aura-2-orion-en` (Male)
- `aura-2-perseus-en` (Male)

### Adjusting Temperature

Higher temperature = more creative responses:

```python
temperature=0.7,  # Range: 0.0 to 1.5
```

## Project Structure

```
.
├── livekit_interviewer.py  # Main executable script
├── requirements.txt         # Python dependencies
├── .env.example            # Example environment variables
├── .env                    # Your actual API keys (git ignored)
└── README.md               # This file
```

## Troubleshooting

### API Key Errors

If you see "API key missing" warnings:
- Check that all keys are set in `.env`
- Make sure you're loading the environment variables correctly
- Verify keys are valid by testing them directly on the service dashboards

### Connection Issues

If the agent can't connect to LiveKit:
- Verify your `LIVEKIT_URL` is correct
- Check that your API key and secret are valid
- Ensure you have internet connectivity

### Voice Issues

If you can't hear the agent or it can't hear you:
- Check your microphone and speaker permissions
- Test your audio devices with other applications
- Verify Deepgram API key is valid

## Advanced Features

### Adding Custom Interview Questions

Modify the `InterviewAssistant` class instructions:

```python
instructions = """
You are a professional interviewer. Focus on:
1. Technical skills in Python and React
2. Experience with cloud platforms
3. Problem-solving abilities

Ask challenging but fair questions.
"""
```

### Processing PDF Job Postings

If the job posting is a PDF:

```bash
export JOB_URL="https://example.com/job-description.pdf"
python livekit_interviewer.py
```

The script automatically detects PDF files and extracts text accordingly.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Acknowledgments

- Based on the [Cerebras Inference Cookbook](https://github.com/Cerebras/Cerebras-Inference-Cookbook)
- Built with [LiveKit Agents Framework](https://github.com/livekit/agents)
- Powered by [Cerebras](https://cerebras.ai/) for ultra-fast inference

## Resources

- [LiveKit Documentation](https://docs.livekit.io/)
- [Cerebras API Docs](https://inference-docs.cerebras.ai/)
- [Deepgram API Docs](https://developers.deepgram.com/)
- [Original Notebook](https://github.com/Cerebras/Cerebras-Inference-Cookbook/blob/main/agents/livekit_interviewer.ipynb)

## Support

For issues and questions:
- Check the [LiveKit Discord](https://discord.gg/livekit)
- Visit [Cerebras Community](https://cerebras.ai/community)
- Open an issue on this repository
