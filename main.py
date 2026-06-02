from fastapi import FastAPI
from pydantic import BaseModel, Field
from controller import (
add_data, get_data, get_losses, get_profits, get_highest_income_month, get_lowest_income_month
)


app = FastAPI()

class Tracker(BaseModel):
  month:str
  income:int
  expenses:int

@app.post("/add")
def create_monthly_tracker(month:Tracker):
  result = add_data(month.month, month.income, month.expenses)
  if result:
    return {"result":"Record created successfully", "data": result}
  return {"result":"something went wrong"}


@app.get("/account")
def get_all_account():
  result = get_data()
  if result:
    return {
      "message":"Fetched successfully",
      "data":result
    }

@app.get("/losses")
def my_losses():
  result = get_losses()
  month_count = len(result)
  month = f"I lossed for: {month_count} Month"
  if result:
    return {
      "message":"Fetch Successfully",
      "month_count":month,
      "data":result
    }
  return {"message":"Something went wrong"}



@app.get("/gains")
def my_profits():
  result = get_profits()
  month_count = len(result)
  month = f"I lossed for: {month_count} Month"
  if result:
    return {
      "message":"Fetch Successfully",
      "month_count":month,
      "data":result
    }
  return {"message":"Something went wrong"}


@app.get("/highest-income")
def highest_income_month():
  result = get_highest_income_month()
  if result:
    return {
      "message":"Fetch completed",
      "data":result
    }


@app.get("/lowest-income")
def lowest_income_month():
  result = get_lowest_income_month()
  if result:
    return {
      "message":"Fetch completed",
      "data":result
    } 