# 🇪🇸 Spanish Vocabulary Generator

A powerful AI-powered application that transcribes Spanish audio/video files and generates comprehensive vocabulary lists with English translations, frequency analysis, and verb lemmatization.

## ✨ Features

- **🎯 AI Transcription**: Uses OpenAI Whisper for accurate Spanish speech recognition
- **🔤 Smart Lemmatization**: Automatically converts conjugated verbs to infinitive form
- **🌐 English Translations**: Provides English translations for all Spanish words
- **📊 Frequency Analysis**: Ranks words by frequency of occurrence
- **📈 Interactive Visualizations**: Charts and graphs for data analysis
- **💾 Export Options**: Download results as CSV or Excel files
- **🎨 Modern UI**: Beautiful Streamlit interface with responsive design

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- FFmpeg (for audio/video processing)

### Step 1: Install FFmpeg

**Windows:**
1. Download FFmpeg from [https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)
2. Extract to a folder (e.g., `C:\ffmpeg`)
3. Add `C:\ffmpeg\bin` to your system PATH

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt update
sudo apt install ffmpeg
```

### Step 2: Clone and Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd SpanishVocabApp

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Download Spanish language model for spaCy
python -m spacy download es_core_news_sm
```

## 🎯 Usage

### Running the Application

```bash
# Make sure your virtual environment is activated
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### How to Use

1. **Upload File**: Use the sidebar to upload a Spanish audio or video file
   - Supported formats: MP3, WAV, MP4, AVI, MOV, MKV, FLV
   
2. **Start Analysis**: Click "Start Transcription & Analysis" to begin processing
   
3. **Review Results**: 
   - View the transcribed text
   - Examine the vocabulary list with translations
   - Analyze word frequencies and rankings
   
4. **Export Data**: Download results as CSV or Excel files
   
5. **Visualize**: Explore interactive charts and graphs

## 🔧 Technical Details

### AI Models Used

- **OpenAI Whisper**: Speech-to-text transcription (medium model for optimal speed/accuracy)
- **spaCy**: Natural language processing and Spanish lemmatization
- **Google Translate API**: English translations

### Key Functions

- **`load_models()`**: Loads Whisper and spaCy models with caching
- **`transcribe_audio()`**: Handles audio transcription with temporary file management
- **`clean_and_lemmatize_text()`**: Processes text and converts verbs to infinitive form
- **`get_english_translations()`**: Fetches English translations for Spanish words
- **`create_vocabulary_dataframe()`**: Generates structured vocabulary data

### Data Processing Pipeline

1. **Audio Input** → Whisper transcription → Spanish text
2. **Text Cleaning** → Remove punctuation, convert to lowercase
3. **Lemmatization** → Convert conjugated verbs to infinitives
4. **Translation** → Get English equivalents for all words
5. **Analysis** → Count frequencies, rank words, generate statistics
6. **Output** → Interactive tables, charts, and downloadable files

## 📁 Project Structure

```
SpanishVocabApp/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── venv/              # Virtual environment (created during setup)
```

## 🎨 Customization

### Styling

The application uses custom CSS classes for consistent styling:
- `.main-header`: Main title styling
- `.sub-header`: Section headers
- `.upload-section`: File upload area styling
- `.results-section`: Results display styling
- `.metric-card`: Statistics display styling

### Model Configuration

You can modify the Whisper model size in `load_models()`:
- `"tiny"`: Fastest, least accurate
- `"base"`: Fast, good accuracy
- `"small"`: Balanced speed/accuracy
- `"medium"`: Current default (recommended)
- `"large"`: Most accurate, slowest

## 🐛 Troubleshooting

### Common Issues

1. **FFmpeg not found**: Ensure FFmpeg is installed and in your system PATH
2. **Model download errors**: Check internet connection and try running the app again
3. **Memory issues**: Use smaller Whisper models for large files
4. **Translation errors**: Google Translate API may have rate limits

### Performance Tips

- Use smaller audio/video files for faster processing
- Close other applications to free up memory
- Use the "tiny" or "base" Whisper model for quick results

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- OpenAI for the Whisper speech recognition model
- Explosion AI for spaCy natural language processing
- Google Translate for language translation services
- Streamlit for the web application framework

## 📞 Support

If you encounter any issues or have questions, please:
1. Check the troubleshooting section above
2. Search existing issues on GitHub
3. Create a new issue with detailed information about your problem

---

**Happy Spanish Learning! 🇪🇸📚**
