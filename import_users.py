import  csv
import  sqlite3
from  pathlib import  Path

def main():

      fodldir = Path(__file__).parent

      storedb = sqlite3.connect( foldir  / "studnts.db  ")


      storedb.execute(" ""CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, score INTEGER)"" ")



        with open(foldir / "students!.csv", encoding="utf-8" , newline=''  ) as file:

        for user in csv.DictReader(file):

            storedb.execute("INSERT INTO stusers (name , email)  VALUES (?, ?)            
                             ON CONFLICT(email) DO NOTHING """ , (user["name"], user["email"]))
                             storedb.commit()


                             for name, email in storedb.execute("SELECT name, email FROM students ORDER BY name"):
                                print(name ,  email)

                                storedb.close()

                                if __name__ == "__main__":
                                    main()