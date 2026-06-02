from models import Monthly_Records
from sqlmodel import Session, SQLModel, select
from dbconn import engine


def create_db_and_tables():
  SQLModel.metadata.create_all(engine)

# create_db_and_tables()

# create monthly own
def add_data(month, income, expenses):
  # ensure variables are always defined to avoid UnboundLocalError
  profit = 0
  loss = 0

  if (income > expenses):
    profit = income - expenses
  elif (income < expenses):
    loss = expenses - income

  create_account = Monthly_Records(month=month, income=income, expenses=expenses, profit=profit, loss=loss )

  with Session(engine) as session:
    session.add(create_account)
    session.commit()
    session.refresh(create_account)
    # return the created record with any DB-populated fields (e.g. id)
    return create_account.model_dump()


# get all table data
def get_data():
  with Session(engine) as session:
    statement = select(Monthly_Records)
    result = session.exec(statement)
    return result.all()



# get row using where clause (loss)
def get_losses():
  with Session(engine) as session:
    statement = select(Monthly_Records).where(Monthly_Records.loss > Monthly_Records.profit)
    result = session.exec(statement)
    return result.all()
  
# get row using where clause (profit)
def get_profits():
  with Session(engine) as session:
    statement = select(Monthly_Records).where(Monthly_Records.profit > Monthly_Records.loss)
    result = session.exec(statement)
    return result.all()

# get the month with the highest income
def get_highest_income_month():
  with Session(engine) as session:
    statement = select(Monthly_Records).order_by(Monthly_Records.income.desc()).limit(1)
    result = session.exec(statement)
    return result.first()
  
# get the month with the highest income
def get_lowest_income_month():
  with Session(engine) as session:
    statement = select(Monthly_Records).order_by(Monthly_Records.income.asc()).limit(1)
    result = session.exec(statement)
    return result.first()