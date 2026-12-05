from pydantic import Field, BaseModel


class CreateNote(BaseModel):
    title: str = Field(min_length=1, max_length=50)
    description: str = Field(min_length=1)

class NoteResponse(CreateNote) :
    id : int
    
class NoteUpdate(BaseModel) : 
    title: str | None = Field(default=None,min_length=1, max_length=50)
    description: str | None = Field(default=None, min_length=1)