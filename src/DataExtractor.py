import pandas as pd
from pathlib import Path
from docx import Document

# Build the file path to the review doc in the data folder
script_dir = Path(__file__).parent
parent_dir = script_dir.parent
reviewDoc = parent_dir / "data" / "sampleBookReviews.docx"

class Review:
    def __init__(self, title):
        self.title = title
        self.textContent = ""
        self.series = ""
        self.author = ""
        self.dateFinished = ""
        self.genre = ""
        self.starRating = ""

    def setTitle(self, newTitle):
        self.title = newTitle

    def setTextContent(self, newContent):
        self.textContent = newContent

    def setSeries(self, newSeries):
        self.series = newSeries

    def setAuthor(self, newAuthor):
        self.author = newAuthor

    def setDateFinished(self, newDate):
        self.dateFinished = newDate

    def setGenre(self, newGenre):
        self.genre = newGenre

    def setStarRating(self, newRating):
        self.starRating = newRating

    def print(self):
        print("title: " + self.title + ",")
        print("text content: " + str(self.textContent) + ",")
        print("author: " + self.author + ",")
        print("date finished: " + self.dateFinished + ",")
        print("genre: " + self.genre + ",")
        print("star rating: " + self.starRating + ",")
        print("\n")


def readDoc():
    try:
        document = Document(reviewDoc)
        reviews = []
        revCounter = 0

        # we cant iterate through paragraphs and tables at the same time, so first we read the titles and text contents
        for para in document.paragraphs:
            if para.style.name == "Heading 2":
                reviews.append(Review(para.text))
            if para.style.name == "Heading 4":
                reviews[-1].setSeries(para.text)
            # if para.style.name == "Normal":
            #     # TODO: add text content to review objects
            #     # never tested this idk if it works yet
            #     reviews[-1].setTextContent(para.text)

        # next iterate through tables and add them to review objects
        for table in document.tables:
            reviews[revCounter].setAuthor(table.cell(1,0).text)
            reviews[revCounter].setDateFinished(table.cell(1,1).text)
            reviews[revCounter].setGenre(table.cell(1,2).text)
            # parse star rating into a regular integer
            sliceIndex = table.cell(1,3).text.find("/")
            reviews[revCounter].setStarRating(table.cell(1,3).text[:sliceIndex])
            revCounter += 1

        return reviews
    except Exception as e:
        return f"Error reading document: {e}"

def convertDocToCsv():
    try:
        reviews = readDoc()
        data = []
        for rev in reviews:
            data.append([rev.title, rev.textContent, rev.series, rev.author, rev.dateFinished, rev.genre, rev.starRating])
        df = pd.DataFrame(data, columns=["Title", "Text Content", "Series", "Author", "Date Finished", "Genre", "Star Rating"])
        return df.to_csv("reviews.csv", index=False)
    except Exception as e:
        return f"Error converting document to CSV: {e}"

def createOutputCsvFile():
    try:
        file = open("reviews.csv", "w")
        file.write(convertDocToCsv())
        file.close()
    except Exception as e:
        print(f"Error creating CSV file: {e}")

createOutputCsvFile()