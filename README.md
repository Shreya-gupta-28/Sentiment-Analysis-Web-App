# SentimentScope

A Flask-based web application that performs sentiment analysis on user-entered text. The application analyzes text using TextBlob and VADER Sentiment Analysis, classifying it as Positive, Negative, or Neutral while displaying sentiment scores and text statistics.

## Features

* Sentiment classification (Positive, Negative, Neutral)
* Polarity score using TextBlob
* Subjectivity score using TextBlob
* VADER compound sentiment score
* Sentiment strength visualization
* Word count and character count
* Modern and responsive user interface
* Automatic scrolling to analysis results

## Technologies Used

* Python
* Flask
* TextBlob
* VADER Sentiment
* HTML
* CSS

## Project Structure

```text
SentimentScope/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
```

2. Navigate to the project directory:

```bash
cd SentimentScope
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Run the Flask application:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## How It Works

1. The user enters text into the input box.
2. Flask receives the submitted text.
3. TextBlob calculates:

   * Polarity
   * Subjectivity
4. VADER calculates:

   * Compound sentiment score
5. The application classifies the sentiment as:

   * Positive
   * Negative
   * Neutral
6. Results are displayed along with sentiment metrics and text statistics.

## Example Output

Input:

```text
The movie is not that bad.
```

Output:

```text
Sentiment: Positive
Polarity: -0.70
Subjectivity: 0.67
VADER Score: 0.43
```

## Future Improvements

* Emotion detection
* Sentiment history tracking
* Sentiment charts and visualizations
* Support for multiple languages
* Transformer-based sentiment models