import csv
class Transaction:

   def __init__(self,date,amount,type,category):
       self.date = date
       self.amount = float(amount)
       self.type = type
       self.category = category

   def displayInfo(self):
      print(f"Date: {self.date}")
      print(f"Amount:  {self.amount}")
      print(f"Type:  {self.type}")
      print(f"Category:  {self.category}")

class FinanceManager:
    def __init__(self):
        self.transactions = []

    def addTransaction(self,transaction):
        self.transactions.append(transaction)
        print("Transaction added successfully")

    def generateReport(self):
        print("Generating report...")
        income = 0
        expenses = 0
        for transaction in self.transactions:
            if(transaction.type == "income"):
                income +=transaction.amount
            elif(transaction.type == "expense"):
                expenses += transaction.amount
        savings = (income - expenses)
        print(f"Total income: ${income}")
        print(f"Total expenses: ${expenses}")
        print(f"Total savings: ${savings}")

    def filterByCategory(self,category):
      print(f"Filtered transactions by category {category}")
      try:
          FilteredTransactions = []
          for transaction in self.transactions:
              if(transaction.category == category):
                  FilteredTransactions.append(transaction)
          if not FilteredTransactions:
              raise Exception("category not found")
          for transaction in FilteredTransactions:
              transaction.displayInfo()
      except Exception as e:
          print(e)




      except Exception as e:
          print(e)



    def savetoFile(self,filename):
     try:
            with open(filename,"w") as cvsfile:
                writer = csv.writer(cvsfile)
                writer.writerow(["Date","Amount","Type","Category"])
                for transaction in self.transactions:
                    writer.writerow([transaction.date,transaction.amount,transaction.type,transaction.category])
            print("Transactions saved to file succesfully")
     except Exception as e:
         print(f"Error saving to file: {e}")





    def loadFromFile(self, filename):
        try:
            with open(filename, 'r') as file:
                reader = csv.DictReader(file)
                self.transactions = []
                for row in reader:
                    self.transactions.append(
                        Transaction(row['Date'], float(row['Amount']), row['Type'], row['Category']))
            print("Transactions loaded from file successfully.")
        except Exception as e:
            print(f"Error loading from file: {e}")

    def getTopExpenses(self,n):

       expenses =[t for t in self.transactions if t.type == "expense"]
       for a in range(len(expenses)):
         for b in range(a+1,len(expenses)):
           if(expenses[a].amount < expenses[b].amount):
                   expenses[a],expenses[b] = expenses[b],expenses[a]

       topExpenses = expenses[:n]
       for transaction in topExpenses:
        transaction.displayInfo()





    def getCategorySummary(self):
      categorySummary ={}
      for transaction in self.transactions:
              if transaction.category not in categorySummary:
                categorySummary[transaction.category] = {"income":0,"expenses":0}
              if transaction.type == "income":
                  categorySummary[transaction.category]["income"] += transaction.amount
              elif transaction.type == "expense":
                  categorySummary[transaction.category]["expenses"] += transaction.amount

      for category,total in categorySummary.items():
          print(f"Category: {category}, Total: {total}")





if __name__ == "__main__":
   manager = FinanceManager()

   while (True):
      print("Welcome to the Personal Finance Management System")
      print("1. Add Transaction")
      print("2. Generate Report")
      print("3. Filter by Category")
      print("4. Save to File")
      print("5. Load from File")
      print("6. Get Top Expenses")
      print("7. Get Category Summary")
      print("8. Exit")

      a = int(input("Select an option: "))



      if(a == 1):
       try:
        print("Enter transaction details:")
        date =input("Date (YYYY-MM-DD):")
        amount = float(input("Amount: "))
        type = input("Type (income/expense): ")
        if type not in["income","expense"]:
            raise ValueError("Invalid transaction type")
        category = input("Category: ")
        transaction =Transaction(date,amount,type,category)
        manager.addTransaction(transaction)
        manager.generateReport()
       except ValueError as e:
          print(f"Invalid input: {e}")
      elif(a == 2):
        manager.generateReport()
      elif(a == 3):
        category = input("Enter a category: ")
        manager.filterByCategory(category)

      elif(a == 4):
        filename = input("Enter a filename: ")
        manager.savetoFile(filename)

      elif(a == 5):
        filename = input("Enter a filename: ")
        manager.loadFromFile(filename)
      elif(a == 6):
        n = int(input("Enter number of top expenses: "))
        manager.getTopExpenses(n)
      elif(a == 7):
        manager.getCategorySummary()
      elif(a == 8):
        break
      else:
          print("Invalid selection")





