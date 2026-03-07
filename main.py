from fastapi import FastAPI, HTTPException, Response
from random import randint
from datetime import datetime
from typing import Any      # This is used to remove the error that was showing because of the psuedo database(array of dictionary)

from sqlmodel import create_engine      

# These commands can be found in the FastAPI docs for database connection and are always the same. 
sqlite_file_name = "database.db"        # This file will be created in your current working directory
sqlite_url = f"sqlite:///{sqlite_file_name}"    # This is the connection string

connect_args = {"check_same_thread" : False}
engine = create_engine(sqlite_url, connect_args=connect_args)       # Used for interaction with the database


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

data : Any = [
    {
        "campaign_id" : 1,
        "name": "Summer Launch",
        "due_date" : datetime.now(),
        "created_at" : datetime.now()
    },
    {
        "campaign_id" : 2,
        "name": "Winter Launch",
        "due_date" : datetime.now(),
        "created_at" : datetime.now()
    }
]

# Creating a new endpoint to retrieve all campaigns we are working with. 
@app.get("/campaigns")
async def read_campaigns():
    return {"campaigns": data}


# New endpoint to retrieve campaigns using ID
@app.get("/campaigns/{id}")
async def read_campaign(id: int):
    for campaign in data:
        if campaign.get("campaign_id") == id:
            return {"campaign": campaign}
    raise HTTPException(status_code=404)

# We have the ability to read message from the request body {async def create_campaign(request : Request) -> When we look in docs we wont be able to pass in data, 
# but when we use (body: dict[str , Any]) fastAPI will understand we are expecting data and will allow to pass data in the API docs page}
# and we remove the body = await request.json()

@app.post("/campaigns", status_code=201)
async def create_campaign(body: dict[str , Any]):           #new campaign will be a dictionary following the campaign structure, and it will be in the memory (that is once the app is restarted the data will be lost, this is just for testing purposes)
    new_campaign : Any = {
        "campaign_id" : randint(100,1000),
        "name" : body.get("name") ,
        "due_date" : body.get("due_date"),
        "created_at" : datetime.now()
    }                   
    data.append(new_campaign)
    return {"campaign": new_campaign}


# This endpoint will allow us to update a campaign using the ID. 
@app.put("/campaigns/{id}")
async def update_campaign(id : int ,body: dict[str , Any]):
    
    for index, campaign in enumerate(data):
        if campaign.get("campaign_id") == id:

            updated_campaign : Any = {
                "campaign_id" : id,
                "name" : body.get("name") ,
                "due_date" : body.get("due_date"),
                "created_at" : campaign.get("created_at")
            }

            data[index] = updated_campaign
            return {"campaign" : updated_campaign}
    
    raise HTTPException(status_code=404)



# This endpoint will allow us to delete a campaign using the ID. 
@app.delete("/campaigns/{id}")
async def delete_campaign(id : int):
    
    for index, campaign in enumerate(data):
        if campaign.get("campaign_id") == id:
            data.pop(index)
            return Response(status_code=204)          
    raise HTTPException(status_code=404)

# The HTTP 204 (No Content) status code indicates that the server successfully processed the request, but is not returning any content in the response body