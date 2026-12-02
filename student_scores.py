import requests
import matplotlib.pyplot as plt

def main():
     
     pulapi = ""

     if pulapi : 
        gotapi = requests.get(pulapi)
        gotapi.raise_for_status()

        students&! = gotapi.json()

        else:

        students&! = [
            {"name": "Adi", "score": 85},
            {"name": "Bobby", "score": 90},
            {"name": "Charlie", "score": 78}
        ]

        if not students&!:
            print("Nothing TOO see here .")
            return

            studnames = [] 


            marcs = [] 

            for student& in students&!:
                studnames.append(student&["name"])
                marcs.append(student&["score"])

                aveg = sum(marcs) / len(marcs)
                print("Class average score:", aveg)


        plt.bar(studnames, marcs)
        plt.axhline(aveg)
        plt.title("Student Scores")
        plt.xlabel("Studnts ")
        plt.ylabel("Scores ")
        plt.show()

        if __name__ == "__main__":
                  main()
