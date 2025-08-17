# 🇪🇸 Spanish Vocabulary Generator

A powerful AI-powered application that analyzes Spanish text through multiple input methods and generates comprehensive vocabulary lists with English translations, frequency analysis, difficulty level tagging, and verb lemmatization.

## ✨ Features

- **🎯 Multiple Input Methods**: 
  - AI transcription using OpenAI Whisper for audio/video files
  - Direct text input for instant analysis
  - Web article extraction from Spanish URLs
- **🔤 Smart Lemmatization**: Automatically converts conjugated verbs to infinitive form using spaCy
- **🌐 English Translations**: Provides English translations for all Spanish words
- **📊 Frequency Analysis**: Ranks words by frequency of occurrence with interactive charts
- **🎯 Difficulty Level Tagging**: Automatically categorizes words as Beginner/Intermediate/Advanced
- **🔗 Verb Conjugation Links**: Direct links to WordReference for verb conjugation
- **📈 Interactive Visualizations**: Charts and graphs for data analysis
- **💾 Export Options**: Download results as CSV or Excel files
- **🎨 Modern UI**: Beautiful Streamlit interface with responsive design and mobile-friendly controls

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

# Download Spanish language model for spaCy (large model for better accuracy)
python -m spacy download es_core_news_lg
```

## 🎯 Usage

### Running the Application

```bash
# Make sure your virtual environment is activated
streamlit run app.py
```

```windows
python -m streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### How to Use

The application offers **three different input methods** for analyzing Spanish text:

#### 1. 📁 Upload Audio/Video File
- **Supported formats**: MP3, WAV, MP4, AVI, MOV, MKV, FLV
- **Process**: Upload file → Click "Start Analysis" → AI transcription → Vocabulary analysis
- **Best for**: Audio lessons, podcasts, video content, recorded conversations

#### 2. 📝 Paste Spanish Text
- **Process**: Paste text directly → Click "Analyze This Text" → Instant vocabulary analysis
- **Best for**: Quick analysis of written text, homework review, grammar exercises
- **Mobile-friendly**: Dedicated button for easy mobile use

#### 3. 🌐 URL to Spanish Article
- **Process**: Paste article URL → Click "Start Analysis" → Web scraping → Vocabulary analysis
- **Best for**: News articles, blog posts, online content, research materials
- **Works best with**: Text-heavy content like news, blogs, and articles

### Analysis Results

After processing, you'll get:

1. **📝 Text Content**: Original transcribed/extracted text
2. **📊 Statistics**: Word counts, unique words, frequency metrics
3. **📚 Vocabulary List**: 
   - Spanish words with English translations
   - Difficulty level tags (🟢 Beginner, 🟡 Intermediate, 🔴 Advanced)
   - Frequency counts and rankings
   - Interactive hyperlinks to WordReference
   - Verb conjugation links for Spanish verbs
4. **📈 Visualizations**: Frequency charts, word length distributions
5. **💾 Export Options**: Download as CSV or Excel files

### Difficulty Level Filtering

Use the sidebar to filter vocabulary by difficulty level:
- **🟢 Beginner**: Common words, high-frequency vocabulary
- **🟡 Intermediate**: Medium-frequency words, some complexity
- **🔴 Advanced**: Low-frequency words, technical or specialized vocabulary

## 🔧 Technical Details

### AI Models Used

- **OpenAI Whisper**: Speech-to-text transcription (medium model for optimal speed/accuracy)
- **spaCy**: Natural language processing and Spanish lemmatization (es_core_news_lg model)
- **Google Translate API**: English translations via deep_translator
- **Web Scraping**: BeautifulSoup for article text extraction

### Key Functions

- **`load_models()`**: Loads Whisper and spaCy models with caching
- **`transcribe_audio()`**: Handles audio transcription with temporary file management
- **`clean_and_lemmatize_text()`**: Processes text and converts verbs to infinitive form
- **`get_english_translations()`**: Fetches English translations for Spanish words
- **`extract_article_text()`**: Scrapes and extracts text from Spanish web articles
- **`get_difficulty_level()`**: Determines word difficulty based on frequency and complexity
- **`create_vocabulary_dataframe()`**: Generates structured vocabulary data with difficulty levels

### Data Processing Pipeline

1. **Input Processing** → Audio transcription OR text input OR web scraping
2. **Text Cleaning** → Remove punctuation, convert to lowercase
3. **Lemmatization** → Convert conjugated verbs to infinitives using spaCy
4. **Translation** → Get English equivalents for all words
5. **Difficulty Analysis** → Categorize words by complexity and frequency
6. **Output Generation** → Interactive tables, charts, and downloadable files

## 📁 Project Structure

```
SpanishVocabApp/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── setup.bat          # Windows setup script
├── setup.ps1          # PowerShell setup script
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
- `.vocab-table`: Vocabulary table styling
- `.difficulty-beginner/intermediate/advanced`: Difficulty level styling
- `.conjugate-link`: Verb conjugation link styling

### Model Configuration

You can modify the Whisper model size in `load_models()`:
- `"tiny"`: Fastest, least accurate
- `"base"`: Fast, good accuracy
- `"small"`: Balanced speed/accuracy
- `"medium"`: Current default (recommended)
- `"large"`: Most accurate, slowest

**spaCy Model Options** (in `load_models()`):
- `"es_core_news_sm"`: Smallest, fastest
- `"es_core_news_md"`: Medium size
- `"es_core_news_lg"`: Current default (best accuracy)

## 🐛 Troubleshooting

### Common Issues

1. **FFmpeg not found**: Ensure FFmpeg is installed and in your system PATH
2. **Model download errors**: Check internet connection and try running the app again
3. **Memory issues**: Use smaller Whisper models for large files
4. **Translation errors**: Google Translate API may have rate limits
5. **Web scraping failures**: Some websites may block automated requests
6. **spaCy model issues**: Ensure you have the correct Spanish model installed

### Performance Tips

- Use smaller audio/video files for faster processing
- Close other applications to free up memory
- Use the "tiny" or "base" Whisper model for quick results
- For large text analysis, consider breaking into smaller chunks

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- OpenAI for the Whisper speech recognition model
- Explosion AI for spaCy natural language processing
- Google Translate for language translation services
- Streamlit for the web application framework
- WordReference for verb conjugation resources

## 📸 Screenshots

### Main Interface
![Main Interface](screenshots/main-interface.png)
*The main application interface showing the three input methods and welcome screen*

### Audio/Video File Upload
![File Upload](screenshots/file-upload.png)
*Uploading and analyzing Spanish audio/video files with AI transcription*

### Text Input Analysis
![Text Input](screenshots/text-input.png)
*Direct text input for instant vocabulary analysis*

### Article URL Analysis
![Article Analysis](screenshots/article-analysis.png)
*Extracting and analyzing vocabulary from Spanish web articles*

### Vocabulary Results
![Vocabulary Results](screenshots/vocabulary-results.png)
*Comprehensive vocabulary list with difficulty levels, translations, and frequency analysis*

The links in those results point here for example:  [quedar](https://www.wordreference.com/es/en/translation.asp?spen=quedar) ([conjugate](https://www.wordreference.com/conj/esverbs.aspx?v=quedar))

### Interactive Charts
![Interactive Charts](screenshots/interactive-charts.png)
*Frequency analysis charts and word length distribution visualizations*


## 📞 Support

If you encounter any issues or have questions, please:
1. Check the troubleshooting section above
2. Search existing issues on GitHub
3. Create a new issue with detailed information about your problem

---

**Happy Spanish Learning! 🇪🇸📚**
