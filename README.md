#  Task API

This Django API returns:
- A random cat fact fetched from an external API  
- My details (name, email, and stack)  
- A status message and timestamp  

---

##  Developer Information
**Name:** Cosmas David  
**Email:** cosmasdavid@example.com  
**Stack:** Django / Python  

---

##   Tech Stack

Backend: Django (Python)

API: Cat Facts API

Database: SQLite (for local testing)

Tools: PyCharm, Git, GitHub

---

##  How It Works
When the API endpoint is accessed, it fetches a cat fact and combines it with my developer details, returning a JSON response like this:


```json
   {
     "status": "success",
     "user": {
       "name": "Cosmas David",
       "email": "cosmasdavid@example.com",
       "stack": "Django/Python"
     }
     "timestamp": "2025-10-18T14:30:00Z"
     "cat_fact": "Cats have five toes on their front paws but only four on the back ones."
   }

