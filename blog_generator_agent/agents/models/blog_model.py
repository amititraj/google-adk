from pydantic import BaseModel

class BlogModel(BaseModel):    
    linkedin_post: str
    medium_post: str
    