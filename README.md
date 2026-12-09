# book-review-data-analysis

## Project Overview
This is a data analysis project I decided to create to discover insights about my personal opinions of books I have read and how they relate to popular sentiment about those titles. 
## Project Objectives
- automate extraction of my personal reviews
- convert personal reviews into structured data
- prepare data for use in spreadsheets and data analysis
- scrape popular book data and convert to the same format
- uncover insights and answer questions about personal book reviews and their relation to common reviews
## Technologies Used
- Python
- python-docx
- pandas
## How it Works
For years I have been recording personal sentiments about the books I read in a Word document, as well as a rating and a few other pieces of information about each title. The Python script in /src reads this Word doc (from /data) and converts it to `reviews.csv` which I will then use in my data analysis
## How to Run
Simply change your current working directory to /src and run `DataExtractor.py` in a terminal. This will produce `reviews.csv`, which you can then import into a program such as MySQL Workbench to run the provided SQL queries.
