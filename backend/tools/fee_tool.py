fees = {
    "education": 288000,
    "computer science": 250000,
    "business": 180000    
}

def get_fee(course):
    return fees.get(course.lower(), "Coures not found")
