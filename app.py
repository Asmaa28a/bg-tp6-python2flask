#importe flask et la fonction rendertemplate et lobjet request dans le silde 98 113 et 132
from flask import Flask, render_template, request


#import json dans le slide 33
import json


#dans le slide 99
app = Flask(__name__)

#dec dicsuinaire dans le slide 32 
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15}
]


#fonction slide 41
def calculerPoints():

    total = 0
    #les bocle dans le slide 40
    for person in persons:
        
        total = total + person["points"]
        
    return total



def afficherIndex():

    #utilisation de les fonction slide 26
    lignes = len(persons)
    points = calculerPoints()

    #return render_template dans le slide 126
    return render_template("index.html", data=persons, lignes=lignes, points=points)



#donner les routes dans le slide 108
@app.route('/')
def index():
    return afficherIndex()



@app.route('/formAdd')
def formAdd():
    return render_template("formAdd.html")



#marque la route avec la méthode POST pour recevoir les données du formulaire dans le slide 132
@app.route('/addPerson', methods=["POST"])

def addPerson():

    #faire une recuperation des champs du formulaire dans le slide 132
    nom = request.form["nom"]
    prenom = request.form["prenom"]
    
    #convert le text en entier slide 132
    points = int(request.form["points"])
    
    persons.append({"nom": nom, "prenom": prenom, "points": points})
    
    return afficherIndex()



@app.route('/formDelete')
def formDelete():
    return render_template("formDelete.html")


#meme chose que la fonction addPerson mais pour supprimer une personne du tableau dans le slide 132
@app.route('/deletePerson', methods=["POST"])

def deletePerson():

    #recuperation par id 
    id = int(request.form["id"])
   
    if id >= 1 and id <= len(persons):
        persons.pop(id - 1)
    
    return afficherIndex()



#faire la trens formation du tableau en JSON slide 33
@app.route('/dataJson')

def dataJson():
    lignes = len(persons)
    points = calculerPoints()
    contenu = json.dumps({"data": persons, "lignes": lignes, "points": points})
    print(contenu)
    return render_template("dataJson.html", contenu=contenu)


# Ici on lance le serveur Web Flask en mode debug sur le port 5000 (vu dans les slides 91 et 137)
#on lance le serveur dans le slide 91 et 137
if __name__ == '__main__':
    app.run(debug=True)
