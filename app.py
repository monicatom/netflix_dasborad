from flask import Flask, render_template, request
import pandas as pd
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def index():
    # Load cleaned dataset
    df = pd.read_csv("netflix_cleaned.csv")
    
    # Get filter parameter from query string
    content_filter = request.args.get('type', 'All')
    
    # Apply filter if specified
    if content_filter in ['Movie', 'TV Show']:
        filtered_df = df[df['type'] == content_filter]
    else:
        filtered_df = df
        content_filter = 'All'

    # Key aggregations on filtered data
    top_titles = filtered_df['title'].value_counts().head(10).to_dict()
    top_directors = filtered_df['director'].value_counts().head(10).to_dict()
    top_countries = filtered_df['country'].value_counts().head(10).to_dict()
    top_genres = filtered_df['listed_in'].value_counts().head(10).to_dict()
    
    # Stats for display
    stats = {
        'total_content': len(filtered_df),
        'date_range': f"{filtered_df['release_year'].min()} - {filtered_df['release_year'].max()}" if len(filtered_df) > 0 else "N/A"
    }

    # Pass results to template
    return render_template(
        "index.html",
        top_titles=top_titles,
        top_directors=top_directors,
        top_countries=top_countries,
        top_genres=top_genres,
        now=datetime.now(),
        current_filter=content_filter,
        stats=stats
    )

if __name__ == "__main__":
    app.run(debug=True)
