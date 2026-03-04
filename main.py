from fastapi import FastAPI

'''
    app is an instance of FastAPI, which is the main entry point for our application. (We create an instance of FastAPI and assign it to variable app)
    It allows us to define routes, handle requests, and manage the overall behavior of our API.

    /api/v1 is going to be repeated for  all our endpoints, so we can create a root_path variable while instantiating our FastAPI app. 
    This will append root path to all our endpoints (The beginning of the URL to give us the full path). 

    For example, if we have an endpoint defined as @app.get("/campaigns"), the full path to access that endpoint would be /api/v1/campaigns.
'''

app = FastAPI(root_path="/api/v1")


    # Path Operation Function: In OpenAPI and within FastAPI an operation would be one of the HTTP methods (GET, POST, PUT, DELETE, etc.), 
    # that we can use to define how our API should respond to different types of requests. 

    # This is a decorator that defines a route for the HTTP GET method at the root URL ("/"). 
    # When a client sends a GET request to the root URL, the function below will be executed.

@app.get("/")       
async def root():
    return {"note": "Hello World"}


# Creating a new endpoint to retrieve all campaigns we are working with. 
@app.get("/campaigns")
async def read_campaigns():
    return {"campaigns":"retrieved data successfully"}

