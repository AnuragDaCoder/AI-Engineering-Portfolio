from fastapi import FastAPI
#Imports the FastAPI class from the FastAPI library.

app = FastAPI()
#Creates our FastAPI application.


@app.get("/") 
def home():
    return {"message": "Leave Policy RAG API is running!!!"}  #Returns a JSON response.



#What is Swagger UI?
# FastAPI automatically generates interactive API documentation.
# It allows us to:
# See all available API endpoints.
# Test APIs directly from the browser.
# Send requests.
# View responses.

# We don't need React yet to test our backend.


# API	--> Allows applications to communicate
# Endpoint	--> A URL that performs a specific operation
# GETHTTP --> method used to retrieve information
# JSON	--> Common format for exchanging data
# Status 200	-->Request completed successfully
# Swagger UI	-->Interactive API testing interface