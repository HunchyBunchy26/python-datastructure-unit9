student = {
    "name": "Natalie",
    "course": "WebDevelopment",
    "year": 2
}

#to add a key value
student["email"] = "natalie@example.com"

students = {
    "Natalie":{
        "name": "Natalie",
        "course": "WebDevelopment",
        "year": 2
    },
    "Rebecca": {
        "name": "Rebecca",
        "course": "Art",
        "year": 1
    },
    "Michael": {
        "name": "Michael",
        "course": "IT",
        "year": 3
    }
}

#print(students.get("Natalie").get("course"))
#print(students["Rebecca"]["course"])

#this is the safest way to look up the key from dictionary to get result as None rather than an error
#print(student.get("email"))