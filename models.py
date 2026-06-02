from sqlmodel import SQLModel, Field

class Monthly_Records(SQLModel, table=True):
  id:int | None = Field(default=None, primary_key=True)
  month:str
  income:int | None = Field(default=None, index=True)
  expenses:int
  profit:int | None = Field(default=None)
  loss:int | None = Field(default=None)


