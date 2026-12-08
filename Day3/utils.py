
from datetime import datetime
def tidy_name(name):
    return name.strip().title()
def to_usd(ringgit, rate=4.20):
    return round(ringgit/ rate, 2)
if __name__ == "__main__":
    print("TEST:", to_usd(100))

def convert_price(value):
    """Clean a currency string and convert it into float"""   
    value = value.replace("RM","")
    value = value.replace(",","")
    value = value.strip()
    return float(value)
def size_label(amount):
     label = ""
     if(amount >= 1000):
        label = "High"
     elif(amount >= 200):
        label = "Medium"
     else:
        label = "Low"
     return(label)
def month_name(text):
    day = datetime.strptime(text, "%Y-%m-%d")    
    month = day.strftime("%B")
    return (month)