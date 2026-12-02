import json
import sqlite3
import requests


 def main(): 
     
     url = "https://openlibrary.org/search.json?title=the+hobbit&limit=5"
      touchefromurl = requests.get(url) 
      seriesilike = touchefromurl.json()["docs"]


       seriesistored = sqlite3.connect("series.db") 
            seriesistored.execute(" " CREATE TABLE IF NOT EXISTS seriesilike  
            (title TEXT,
             author_name TEXT, 
             first_publish_year INTEGER) 
             "")

     for seriesiwant in seriesilike:
        triu = seriesiwant["title"]
        wrti = " ,".join(seriesiwant.get("author_name",     []))
        yea = seriesiwant.get("first_publish_year")
        seriesistored.execute("INSERT INTO seriesilike (title, author_name, first_publish_year) VALUES (?, ?, ?)", (triu, wrti, yea))
        seriesistored.commit()

        for triu, wrti, yea in seriesistored.execute("SELECT * FROM seriesilike"):
            print(f"Title: {triu}, Author: {wrti}, Year: {yea}")
            seriesistored.close()

            if__name__ == "__main__":
                    main()