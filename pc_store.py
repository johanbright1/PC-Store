import pandas
from fpdf import FPDF

df = pandas.read_csv("pc_parts-v3.csv")
pdf = FPDF(orientation="P", unit="mm", format="A4")
pdf.add_page()

class Store:
    def  __init__(self, d_id):
        self.d_id = d_id

    def available(self):
        stock_a = df.loc[df["id"] == self.d_id, "in stock"].squeeze()
        if stock_a > 0:
            return True
        else:
            return False
    def buy(self):
        df.loc[df["id"] == self.d_id, "in stock"] -= 1
        df.to_csv("pc_parts-v3.csv", index=False)

class Restock:
    def __init__(self, c_id, r_num):
        self.c_id = c_id
        self.r_num = r_num
    def restock_i(self):
            df.loc[df["id"] == self.c_id, "in stock"]  += self.r_num
            df.to_csv("pc_parts-v3.csv", index=False)



print(df)
d_id = int(input("Enter a item id: "))
item_name = df.loc[df["id"] == d_id, "name"].squeeze()
item_price = df.loc[df["id"] == d_id, "price"].squeeze()
item = Store(d_id)

if item.available() == True:
    item.buy()
    name = input("What is your name? ")
    pdf.set_font(family="Times", size=16, style="B")
    pdf.cell(w=50, h=8,
        txt=f"Receipt ID: {d_id}", ln=1)
    pdf.cell(
        w=50, h=8,
        txt=f"Name: {name}", ln=2
    )
    pdf.cell(
        w=50, h=8,
        txt=f"Item: {item_name}", ln=3
    )
    pdf.cell(
        w=50, h=8,
        txt=f"Price: ${item_price}", ln=4
    )
    pdf.output("receipt.pdf")

elif item.available() == False:
    pdf.set_font(family="Times", size=40, style="B")
    pdf.set_text_color(255, 0, 0)
    pdf.cell(
        w=50, h=8,
        txt=f"Item: {item_name}", ln=3
    )
    pdf.cell(
        w=50, h=8,
        txt=f"OUT OF STOCK!", ln=1

    )
    pdf.output("receipt.pdf")

restock = input("Restock item (y/n): ")
if restock == "y":
    c_id = int(input("Enter a item id: "))
    r_num = int(input("Enter a restock number: "))
    restock = Restock(c_id, r_num)
    restock.restock_i()
else:
    pass