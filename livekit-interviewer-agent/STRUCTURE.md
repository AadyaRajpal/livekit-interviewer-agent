# 📁 Project Structure

```
livekit-interviewer-agent/
│
├── livekit_interviewer.py    # ⚡ Main executable - Run this!
├── requirements.txt           # 📦 Python dependencies
├── .env.example              # 🔑 API key template
├── .gitignore                # 🚫 Git ignore file
├── setup.sh                  # 🛠️  Auto setup script (Linux/Mac)
├── test_setup.py             # ✅ Test your configuration
├── README.md                 # 📖 Full documentation
├── QUICKSTART.md             # 🚀 5-minute setup guide
└── LICENSE                   # 📄 MIT License

```

## How to Use This Folder

### For GitHub:
1. Create a new repository on GitHub
2. Upload this entire folder as your repository
3. Done! Users can clone and run immediately

### For Local Use:
1. Download/clone the folder
2. Run: `./setup.sh` (or follow QUICKSTART.md)
3. Add your API keys to `.env`
4. Run: `python livekit_interviewer.py`

## Key Files Explained

**🎯 Essential Files:**
- `livekit_interviewer.py` - The main application
- `requirements.txt` - Install dependencies with `pip install -r requirements.txt`
- `.env.example` - Copy to `.env` and add your API keys

**📚 Documentation:**
- `README.md` - Complete guide with all features
- `QUICKSTART.md` - Fast 5-minute setup

**🔧 Helper Scripts:**
- `setup.sh` - Automated setup (creates venv, installs deps)
- `test_setup.py` - Verify everything is configured correctly

**⚙️ Configuration:**
- `.gitignore` - Prevents committing sensitive files
- `LICENSE` - MIT License for open source

## After Uploading to GitHub

Users will be able to:
```bash
# Clone your repo
git clone https://github.com/yourusername/livekit-interviewer-agent.git
cd livekit-interviewer-agent

# Quick setup
./setup.sh

# Or manual setup
pip install -r requirements.txt
cp .env.example .env
# Edit .env with API keys

# Run
python livekit_interviewer.py
```

That's it! 🎉
