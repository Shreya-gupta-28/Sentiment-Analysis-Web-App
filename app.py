from flask import Flask, render_template, request
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

app = Flask(__name__)
analyzer = SentimentIntensityAnalyzer()

@app.route('/', methods=["GET", "POST"])
def index():
        sentiment = None
        polarity = None
        subjectivity = None
        user_text = ""

        word_count = 0
        char_count = 0
        color = "black"
        vader_compound = 0

        if request.method == "POST":
                user_text = request.form["text"]

                word_count = len(user_text.split())
                char_count = len(user_text)

                scores = analyzer.polarity_scores(user_text)
                vader_compound = scores["compound"]

                analysis = TextBlob(user_text)
                polarity = analysis.sentiment.polarity
                subjectivity = analysis.sentiment.subjectivity

                polarity = round(polarity, 2)
                subjectivity = round(subjectivity, 2)
                vader_compound = round(vader_compound, 2)
                
                if vader_compound >= 0.05:
                        sentiment = "Positive"
                        color = "green"
                elif vader_compound <= -0.05:
                        sentiment = "Negative"
                        color = "red"
                else:
                        sentiment = "Neutral"
                        color = "gray"
                
        return render_template(
                "index.html", 
                sentiment=sentiment,
                polarity=polarity, 
                subjectivity=subjectivity, 
                user_text=user_text,
                word_count=word_count,
                char_count=char_count,
                color=color,
                vader_compound=vader_compound
                )

if __name__ == "__main__":
        app.run(debug=True)
