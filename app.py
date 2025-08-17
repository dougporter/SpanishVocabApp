import streamlit as st
import whisper
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter
import re
import os
import tempfile
from deep_translator import GoogleTranslator
import spacy
from pathlib import Path
import io
import requests
from bs4 import BeautifulSoup
import urllib.parse

# Page configuration
st.set_page_config(
    page_title="Spanish Vocabulary Generator",
    page_icon="🇪🇸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #ff7f0e;
        margin-bottom: 1rem;
    }
    .upload-section {
        background-color: #f0f2f6;
        padding: 2rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .results-section {
        background-color: #ffffff;
        padding: 2rem;
        border-radius: 10px;
        margin: 1rem 0;
        border: 1px solid #e0e0e0;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
        border: 1px solid #dee2e6;
    }
    .vocab-table {
        border-collapse: collapse;
        width: 100%;
        margin: 1rem 0;
    }
    .vocab-table th, .vocab-table td {
        border: 1px solid #ddd;
        padding: 8px;
        text-align: left;
    }
    .vocab-table th {
        background-color: #f2f2f2;
        font-weight: bold;
    }
    .vocab-table a {
        color: #1f77b4;
        text-decoration: none;
        font-weight: 500;
    }
    .vocab-table a:hover {
        color: #ff7f0e;
        text-decoration: underline;
    }
    .difficulty-beginner {
        color: #28a745;
        font-weight: bold;
    }
    .difficulty-intermediate {
        color: #ffc107;
        font-weight: bold;
    }
    .difficulty-advanced {
        color: #dc3545;
        font-weight: bold;
    }
    .conjugate-link {
        color: #28a745 !important;
        font-size: 0.9em;
        font-style: italic;
        text-decoration: none;
        margin-left: 5px;
    }
    .conjugate-link:hover {
        color: #20c997 !important;
        text-decoration: underline;
    }
</style>
""", unsafe_allow_html=True)

# Initialize models and translator
@st.cache_resource
def load_models():
    """Load Whisper model and spaCy model for Spanish"""
    try:
        # Load Whisper model (medium size for good balance of speed/accuracy)
        whisper_model = whisper.load_model("medium")
        
        # Load spaCy Spanish model for lemmatization
        #spacy_model = "es_core_news_sm"
        #spacy_model = "es_core_news_md"
        spacy_model = "es_core_news_lg"
        try:
            nlp = spacy.load(spacy_model)
        except OSError:
            st.warning("Spanish spaCy model {spacy_model} not found. Installing...")
            os.system(f"python -m spacy download {spacy_model}")
            nlp = spacy.load(spacy_model)
        
        return whisper_model, nlp
    except Exception as e:
        st.error(f"Error loading models: {e}")
        return None, None

@st.cache_data
def transcribe_audio(audio_file, _model):
    """Transcribe audio file using Whisper"""
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
            tmp_file.write(audio_file.read())
            tmp_file_path = tmp_file.name
        
        # Transcribe with Spanish language specification
        result = _model.transcribe(tmp_file_path, language="es")
        
        # Clean up temporary file
        os.unlink(tmp_file_path)
        
        return result["text"]
    except Exception as e:
        st.error(f"Transcription error: {e}")
        return None

def clean_and_lemmatize_text(text, nlp):
    """Clean text and convert conjugated verbs to infinitive form"""
    # Remove punctuation and convert to lowercase
    text = re.sub(r'[^\w\s]', ' ', text.lower())
    
    # Process with spaCy for lemmatization
    doc = nlp(text)
    
    # Extract lemmatized words (infinitives for verbs)
    words = [token.lemma_ for token in doc if not token.is_stop and token.is_alpha and len(token.text) > 2]
    
    return words

def get_english_translations(spanish_words):
    """Get English translations for Spanish words"""
    translations = {}
    
    for word in spanish_words:
        try:
            translator = GoogleTranslator(source='es', target='en')
            translation = translator.translate(word)
            translations[word] = translation
        except Exception as e:
            translations[word] = "Translation error"
    
    return translations

def is_spanish_verb(word, nlp):
    """Check if a Spanish word is a verb using spaCy"""
    try:
        doc = nlp(word)
        # Check if the token is a verb (VERB part of speech)
        return any(token.pos_ == "VERB" for token in doc)
    except:
        return False

def extract_article_text(url):
    """Extract text content from a Spanish web article"""
    try:
        # Set headers to mimic a browser request
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        # Make the request
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Parse the HTML
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "header", "footer", "aside"]):
            script.decompose()
        
        # Extract text from common article containers
        article_selectors = [
            'article',
            '[class*="article"]',
            '[class*="content"]',
            '[class*="post"]',
            '[class*="story"]',
            'main',
            '.entry-content',
            '.post-content',
            '.article-content',
            '.story-content'
        ]
        
        article_text = ""
        
        # Try to find article content
        for selector in article_selectors:
            elements = soup.select(selector)
            if elements:
                for element in elements:
                    # Get text and clean it
                    text = element.get_text(separator=' ', strip=True)
                    if len(text) > 100:  # Only consider substantial content
                        article_text += text + " "
                if article_text:
                    break
        
        # If no article content found, try to get main content
        if not article_text:
            main_content = soup.find('main') or soup.find('body')
            if main_content:
                article_text = main_content.get_text(separator=' ', strip=True)
        
        # Clean up the text
        if article_text:
            # Remove extra whitespace
            article_text = re.sub(r'\s+', ' ', article_text)
            # Remove common web elements
            article_text = re.sub(r'Compartir|Comentar|Seguir|Me gusta|Suscribirse|Newsletter|Cookies|Privacidad', '', article_text, flags=re.IGNORECASE)
            article_text = article_text.strip()
            
            return article_text if len(article_text) > 50 else None
        
        return None
        
    except Exception as e:
        st.error(f"Error extracting article text: {e}")
        return None

def get_difficulty_level(word, frequency):
    """Determine difficulty level of a Spanish word based on frequency and complexity"""
    # Common Spanish words (beginner level)
    beginner_words = {
        'el', 'la', 'los', 'las', 'un', 'una', 'unos', 'unas', 'y', 'o', 'pero', 'si', 'no',
        'yo', 'tu', 'el', 'ella', 'nosotros', 'vosotros', 'ellos', 'ellas', 'me', 'te', 'le',
        'nos', 'os', 'les', 'mi', 'tu', 'su', 'nuestro', 'vuestro', 'su', 'este', 'esta',
        'ese', 'esa', 'aqui', 'alli', 'ahora', 'antes', 'despues', 'hoy', 'ayer', 'manana',
        'bien', 'mal', 'bueno', 'buena', 'malo', 'mala', 'grande', 'pequeno', 'nuevo',
        'viejo', 'bonito', 'feo', 'facil', 'dificil', 'mucho', 'poco', 'todo', 'nada',
        'algo', 'nadie', 'siempre', 'nunca', 'tambien', 'tampoco', 'porque', 'cuando',
        'donde', 'como', 'que', 'quien', 'cual', 'cuanto', 'por', 'para', 'con', 'sin',
        'sobre', 'entre', 'detras', 'delante', 'encima', 'debajo', 'dentro', 'fuera'
    }
    
    # Intermediate complexity indicators
    intermediate_indicators = {
        'subjunctive', 'conditional', 'imperfect', 'future', 'preterite', 'gerund',
        'participle', 'reflexive', 'irregular', 'compound'
    }
    
    # Advanced complexity indicators
    advanced_indicators = {
        'subjuntivo', 'condicional', 'imperfecto', 'futuro', 'preterito', 'gerundio',
        'participio', 'reflexivo', 'irregular', 'compuesto', 'literario', 'formal',
        'técnico', 'académico', 'jurídico', 'médico', 'científico'
    }
    
    # Check if it's a beginner word
    if word.lower() in beginner_words:
        return "🟢 Beginner"
    
    # Check for advanced indicators
    if any(indicator in word.lower() for indicator in advanced_indicators):
        return "🔴 Advanced"
    
    # Check for intermediate indicators
    if any(indicator in word.lower() for indicator in intermediate_indicators):
        return "🟡 Intermediate"
    
    # Frequency-based classification
    if frequency >= 10:
        return "🟢 Beginner"  # High frequency = likely common/beginner
    elif frequency >= 5:
        return "🟡 Intermediate"  # Medium frequency = intermediate
    else:
        return "🔴 Advanced"  # Low frequency = likely advanced

def create_vocabulary_dataframe(word_counts, translations):
    """Create a pandas DataFrame with vocabulary information"""
    data = []
    
    for word, count in word_counts.most_common():
        english_translation = translations.get(word, 'N/A')
        difficulty_level = get_difficulty_level(word, count)
        data.append({
            'Spanish Word': word,
            'English Translation': english_translation,
            'Difficulty Level': difficulty_level,
            'Frequency': count,
            'Rank': len(data) + 1
        })
    
    return pd.DataFrame(data)

def main():
    # Initialize session state for text analysis
    if 'analyze_text' not in st.session_state:
        st.session_state.analyze_text = False
    
    st.markdown('<h1 class="main-header">🇪🇸 Spanish Vocabulary Generator</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.2rem;">Upload Spanish audio/video files to generate vocabulary lists with translations and frequency analysis</p>', unsafe_allow_html=True)
    
    # Load models
    with st.spinner("Loading AI models..."):
        whisper_model, nlp = load_models()
    
    if whisper_model is None or nlp is None:
        st.error("Failed to load required models. Please check your installation.")
        return
    
    # Sidebar for input options
    st.sidebar.markdown('<h3 class="sub-header">📥 Input Options</h3>', unsafe_allow_html=True)
    
    # Input method selection
    input_method = st.sidebar.radio(
        "Choose input method:",
        ["📁 Upload Audio/Video File", "📝 Paste Spanish Text", "🌐 URL to Spanish Article"],
        help="Select whether to upload a file, paste text directly, or provide a URL to a Spanish article"
    )
    
    # Difficulty level filter
    st.sidebar.markdown('<h4 class="sub-header">🎯 Difficulty Filter</h4>', unsafe_allow_html=True)
    difficulty_filter = st.sidebar.multiselect(
        "Filter by difficulty level:",
        ["🟢 Beginner", "🟡 Intermediate", "🔴 Advanced"],
        default=["🟢 Beginner", "🟡 Intermediate", "🔴 Advanced"],
        help="Select which difficulty levels to include in the vocabulary list"
    )
    
    uploaded_file = None
    pasted_text = None
    article_url = None
    
    if input_method == "📁 Upload Audio/Video File":
        uploaded_file = st.sidebar.file_uploader(
            "Choose an audio or video file",
            type=['mp3', 'wav', 'mp4', 'avi', 'mov', 'mkv', 'flv'],
            help="Supported formats: MP3, WAV, MP4, AVI, MOV, MKV, FLV"
        )
    elif input_method == "📝 Paste Spanish Text":
        pasted_text = st.sidebar.text_area(
            "Paste Spanish text here:",
            height=200,
            placeholder="Paste your Spanish text here...\n\nExample:\nHola, ¿cómo estás? Me llamo María y vivo en Madrid. Me gusta estudiar español y leer libros.",
            help="Paste any Spanish text to analyze vocabulary and get translations"
        )
        
        # Add a dedicated button for text analysis (mobile-friendly)
        if pasted_text and len(pasted_text.strip()) > 0:
            if st.sidebar.button("📝 Analyze This Text", type="primary", use_container_width=True):
                st.session_state.analyze_text = True
    else:  # URL to Spanish Article
        article_url = st.sidebar.text_input(
            "Enter URL to Spanish article:",
            placeholder="https://www.bbc.com/mundo/articles/...",
            help="Paste a URL to a Spanish article to analyze its vocabulary"
        )
        
        if article_url:
            st.sidebar.info("💡 Tip: Works best with news articles, blog posts, and other text-heavy content")
    
    # Main content area
    # Check if we should analyze text (either from button click or other inputs)
    should_analyze = (
        uploaded_file is not None or 
        (pasted_text and st.session_state.get('analyze_text', False)) or 
        article_url
    )
    
    if should_analyze:
        st.markdown('<div class="upload-section">', unsafe_allow_html=True)
        
        if uploaded_file is not None:
            st.markdown('<h3 class="sub-header">📊 File Information</h3>', unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("File Name", uploaded_file.name)
            with col2:
                st.metric("File Size", f"{uploaded_file.size / 1024 / 1024:.2f} MB")
            with col3:
                st.metric("File Type", uploaded_file.type or "Unknown")
        elif pasted_text:
            st.markdown('<h3 class="sub-header">📝 Text Input Information</h3>', unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Text Length", f"{len(pasted_text)} characters")
            with col2:
                st.metric("Word Count", f"{len(pasted_text.split())} words")
            with col3:
                st.metric("Input Method", "Direct Text")
        else:  # Article URL
            st.markdown('<h3 class="sub-header">🌐 Article URL Information</h3>', unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("URL", article_url[:50] + "..." if len(article_url) > 50 else article_url)
            with col2:
                st.metric("Domain", urllib.parse.urlparse(article_url).netloc)
            with col3:
                st.metric("Input Method", "Article URL")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Analysis button - only show for file upload and article URL
        # Text analysis is handled by the dedicated button in the sidebar
        if uploaded_file is not None or article_url:
            if st.button("🎯 Start Analysis", type="primary", use_container_width=True):
                # Get text from either uploaded file or article URL
                if uploaded_file is not None:
                    with st.spinner("Transcribing audio... This may take a few minutes depending on file size."):
                        transcribed_text = transcribe_audio(uploaded_file, whisper_model)
                        if not transcribed_text:
                            st.error("Failed to transcribe the audio file. Please try again with a different file.")
                            return
                else:  # Article URL
                    with st.spinner("Extracting article text from URL... This may take a moment."):
                        transcribed_text = extract_article_text(article_url)
                        if not transcribed_text:
                            st.error("Failed to extract text from the article URL. Please check the URL and try again.")
                            return
        elif pasted_text and st.session_state.get('analyze_text', False):
            # Handle text analysis from the sidebar button
            transcribed_text = pasted_text
            
            if transcribed_text:
                st.markdown('<div class="results-section">', unsafe_allow_html=True)
                st.markdown('<h3 class="sub-header">📝 Text Content</h3>', unsafe_allow_html=True)
                
                # Display text content
                if uploaded_file is not None:
                    st.text_area("Transcribed Text:", transcribed_text, height=200)
                elif pasted_text:
                    st.text_area("Input Text:", transcribed_text, height=200)
                else:  # Article URL
                    st.text_area("Extracted Article Text:", transcribed_text, height=200)
                
                # Process text for vocabulary
                with st.spinner("Analyzing vocabulary and generating translations..."):
                        # Clean and lemmatize text
                        words = clean_and_lemmatize_text(transcribed_text, nlp)
                        
                        if words:
                            # Count word frequencies
                            word_counts = Counter(words)
                            
                            # Get English translations
                            translations = get_english_translations(set(words))
                            
                            # Create vocabulary DataFrame
                            vocab_df = create_vocabulary_dataframe(word_counts, translations)
                            
                            # Display vocabulary statistics
                            col1, col2, col3, col4 = st.columns(4)
                            with col1:
                                st.metric("Total Words", len(words))
                            with col2:
                                st.metric("Unique Words", len(word_counts))
                            with col3:
                                st.metric("Most Frequent", word_counts.most_common(1)[0][0] if word_counts else "N/A")
                            with col4:
                                st.metric("Average Frequency", f"{np.mean(list(word_counts.values())):.1f}")
                            
                            # Display vocabulary table
                            st.markdown('<h4 class="sub-header">📚 Vocabulary List</h4>', unsafe_allow_html=True)
                            
                            # Show difficulty level summary
                            st.markdown('<h5 class="sub-header">📊 Difficulty Level Summary</h5>', unsafe_allow_html=True)
                            
                            # Count difficulty levels
                            difficulty_counts = vocab_df['Difficulty Level'].value_counts()
                            col1, col2, col3 = st.columns(3)
                            
                            with col1:
                                beginner_count = difficulty_counts.get('🟢 Beginner', 0)
                                st.metric("🟢 Beginner", beginner_count)
                            
                            with col2:
                                intermediate_count = difficulty_counts.get('🟡 Intermediate', 0)
                                st.metric("🟡 Intermediate", intermediate_count)
                            
                            with col3:
                                advanced_count = difficulty_counts.get('🔴 Advanced', 0)
                                st.metric("🔴 Advanced", advanced_count)
                            
                            # Apply difficulty filter
                            if difficulty_filter:
                                filtered_vocab_df = vocab_df[vocab_df['Difficulty Level'].isin(difficulty_filter)]
                            else:
                                filtered_vocab_df = vocab_df
                            
                            # Create vocabulary table with hyperlinks and conjugation links for verbs
                            vocab_with_links = filtered_vocab_df.copy()
                            
                            def create_word_with_links(word):
                                # Base translation link
                                translation_link = f'<a href="https://www.wordreference.com/es/en/translation.asp?spen={word}" target="_blank">{word}</a>'
                                
                                # Check if it's a verb and add conjugation link
                                if is_spanish_verb(word, nlp):
                                    conjugation_link = f' <a href="https://www.wordreference.com/conj/esverbs.aspx?v={word}" target="_blank" class="conjugate-link">(conjugate)</a>'
                                    return translation_link + conjugation_link
                                else:
                                    return translation_link
                            
                            vocab_with_links['Spanish Word'] = vocab_with_links['Spanish Word'].apply(create_word_with_links)
                            
                            # Display as HTML with hyperlinks
                            html_table = vocab_with_links.to_html(escape=False, index=False, classes='vocab-table')
                            st.markdown(html_table, unsafe_allow_html=True)
                            
                            # Also show the original dataframe for reference
                            st.markdown('<h5>📋 Data for Export (without hyperlinks)</h5>', unsafe_allow_html=True)
                            st.dataframe(vocab_df, use_container_width=True)
                            
                            # Download options
                            col1, col2 = st.columns(2)
                            with col1:
                                csv = filtered_vocab_df.to_csv(index=False)
                                if uploaded_file:
                                    file_name = uploaded_file.name.split('.')[0]
                                elif pasted_text:
                                    file_name = "spanish_text"
                                else:  # Article URL
                                    # Extract domain and create a safe filename
                                    domain = urllib.parse.urlparse(article_url).netloc.replace('.', '_')
                                    file_name = f"article_{domain}"
                                st.download_button(
                                    label="📥 Download CSV",
                                    data=csv,
                                    file_name=f"spanish_vocabulary_{file_name}.csv",
                                    mime="text/csv"
                                )
                            
                            with col2:
                                # Create Excel file
                                excel_buffer = io.BytesIO()
                                with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
                                    filtered_vocab_df.to_excel(writer, sheet_name='Vocabulary', index=False)
                                
                                st.download_button(
                                    label="📥 Download Excel",
                                    data=excel_buffer.getvalue(),
                                    file_name=f"spanish_vocabulary_{file_name}.xlsx",
                                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                                )
                            
                            # Visualization
                            st.markdown('<h4 class="sub-header">📈 Frequency Analysis</h4>', unsafe_allow_html=True)
                            
                            # Top 20 words frequency chart
                            top_words = filtered_vocab_df.head(20)
                            fig = px.bar(
                                top_words,
                                x='Spanish Word',
                                y='Frequency',
                                title="Top 20 Most Frequent Words",
                                color='Frequency',
                                color_continuous_scale='viridis'
                            )
                            fig.update_layout(xaxis_tickangle=-45)
                            st.plotly_chart(fig, use_container_width=True)
                            
                            # Word length distribution
                            filtered_vocab_df['Word Length'] = filtered_vocab_df['Spanish Word'].str.len()
                            fig2 = px.histogram(
                                filtered_vocab_df,
                                x='Word Length',
                                title="Distribution of Word Lengths",
                                nbins=20
                            )
                            st.plotly_chart(fig2, use_container_width=True)
                            
                        else:
                            st.warning("No words found in the transcribed text.")
                        
                        # Add reset button for text analysis
                        if pasted_text and st.session_state.get('analyze_text', False):
                            st.markdown('<div style="margin-top: 2rem; text-align: center;">', unsafe_allow_html=True)
                            if st.button("🔄 Analyze New Text", type="secondary", use_container_width=True):
                                st.session_state.analyze_text = False
                                st.rerun()
                            st.markdown('</div>', unsafe_allow_html=True)
                    
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.error("Failed to transcribe the audio file. Please try again with a different file.")
    
    else:
        # Show instructions when no file is uploaded
        st.markdown('<div class="upload-section">', unsafe_allow_html=True)
        st.markdown('<h3 class="sub-header">🚀 How to Use</h3>', unsafe_allow_html=True)
        st.markdown("""
        **Three ways to analyze Spanish text:**
        
        1. **📁 Upload Audio/Video File** - Use AI transcription with Whisper
        2. **📝 Paste Spanish Text** - Direct text input for instant analysis
        3. **🌐 URL to Spanish Article** - Extract and analyze text from web articles
        
        **How to use:**
        1. **Choose your input method** from the sidebar
        2. **Upload a file OR paste Spanish text OR provide article URL**
        3. **Click the appropriate analysis button** (mobile-friendly!)
        4. **Review the vocabulary list** with translations
        5. **Download results** as CSV or Excel files
        6. **Analyze word frequencies** with interactive charts
        
        **Supported file formats:** MP3, WAV, MP4, AVI, MOV, MKV, FLV
        
        **Features:**
        - 🎯 AI-powered transcription using OpenAI Whisper
        - 🔤 Automatic verb conjugation to infinitive form
        - 🌐 English translations for all Spanish words
        - 🔗 Verb conjugation links to WordReference
        - 🎯 Difficulty level tagging (Beginner/Intermediate/Advanced)
        - 📊 Frequency analysis and ranking
        - 📈 Interactive visualizations
        - 💾 Exportable results
        - 📝 Direct text input option
        - 🌐 Web article text extraction
        """)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Show sample vocabulary
        st.markdown('<div class="results-section">', unsafe_allow_html=True)
        st.markdown('<h3 class="sub-header">📚 Sample Vocabulary Output</h3>', unsafe_allow_html=True)
        
        sample_data = {
            'Spanish Word': ['hablar', 'comer', 'vivir', 'trabajar', 'estudiar'],
            'English Translation': ['to speak', 'to eat', 'to live', 'to work', 'to study'],
            'Difficulty Level': ['🟢 Beginner', '🟢 Beginner', '🟢 Beginner', '🟡 Intermediate', '🟡 Intermediate'],
            'Frequency': [15, 12, 8, 6, 4],
            'Rank': [1, 2, 3, 4, 5]
        }
        
        sample_df = pd.DataFrame(sample_data)
        
        # Create sample vocabulary with hyperlinks and conjugation links for verbs
        sample_with_links = sample_df.copy()
        
        def create_sample_word_with_links(word):
            # Base translation link
            translation_link = f'<a href="https://www.wordreference.com/es/en/translation.asp?spen={word}" target="_blank">{word}</a>'
            
            # Check if it's a verb and add conjugation link (all sample words are verbs)
            conjugation_link = f' <a href="https://www.wordreference.com/conj/esverbs.aspx?v={word}" target="_blank" class="conjugate-link">(conjugate)</a>'
            return translation_link + conjugation_link
        
        sample_with_links['Spanish Word'] = sample_with_links['Spanish Word'].apply(create_sample_word_with_links)
        
        # Display as HTML with hyperlinks
        sample_html_table = sample_with_links.to_html(escape=False, index=False, classes='vocab-table')
        st.markdown(sample_html_table, unsafe_allow_html=True)
        
        # Also show the original dataframe for reference
        st.markdown('<h5>📋 Sample Data for Reference (without hyperlinks)</h5>', unsafe_allow_html=True)
        st.dataframe(sample_df, use_container_width=True)
        
        st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
