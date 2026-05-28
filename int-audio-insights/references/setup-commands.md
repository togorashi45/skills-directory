# Setup Commands

## macOS (Homebrew)
```bash
brew install ffmpeg
python3 -m pip install -U openai-whisper
```

## Ubuntu / Debian
```bash
sudo apt update
sudo apt install -y ffmpeg python3 python3-pip
python3 -m pip install -U openai-whisper
```

## Windows (recommended via WSL)
```bash
sudo apt update
sudo apt install -y ffmpeg python3 python3-pip
python3 -m pip install -U openai-whisper
```

## Quick verification
```bash
python3 --version
ffmpeg -version
whisper --help
```
