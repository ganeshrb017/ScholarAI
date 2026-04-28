import json

with open("data/scholarships.json") as f:
    data = json.load(f)

states = ["Karnataka","Maharashtra","Tamil Nadu","Kerala","Delhi","Any"]
categories = ["General","OBC","SC","ST","Minority"]
courses = ["Engineering","Medical","Science","Commerce","Arts","Any"]

base = [
    ("HDFC Scholarship","https://hdfcbank.com"),
    ("Tata Trust Scholarship","https://tatatrusts.org"),
    ("Reliance Foundation Scholarship","https://reliancefoundation.org"),
    ("Google Generation Scholarship","https://buildyourfuture.withgoogle.com"),
    ("Amazon Future Engineer","https://amazonfutureengineer.com"),
    ("Microsoft Scholarship","https://microsoft.com")
]

count = len(data) + 1

for i in range(100 - len(data)):
    name, link = base[i % len(base)]
    data.append({
        "name": f"{name} #{count}",
        "income_limit": 200000 + (i % 5)*200000,
        "category": categories[i % len(categories)],
        "state": states[i % len(states)],
        "course": courses[i % len(courses)],
        "description": f"{name} for eligible students in {states[i % len(states)]}.",
        "link": link
    })
    count += 1

with open("data/scholarships.json","w") as f:
    json.dump(data,f,indent=2)

print("✅ Dataset ready (~100 entries)")