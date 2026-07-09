import pandas as pd
import random
from faker import Faker

fake = Faker("en_IN")

random.seed(42)

regions = {
    "North": ["Delhi", "Chandigarh", "Jaipur", "Lucknow"],
    "South": ["Bangalore", "Chennai", "Hyderabad", "Kochi"],
    "East": ["Kolkata", "Bhubaneswar", "Patna", "Guwahati"],
    "West": ["Mumbai", "Pune", "Ahmedabad", "Surat"]
}

categories = {
    "Electronics": {
        "Mobiles": [
            "iPhone 16",
            "Samsung S25",
            "OnePlus 13",
            "Pixel 9"
        ],
        "Laptops": [
            "MacBook Air",
            "Dell XPS",
            "HP Pavilion",
            "Lenovo ThinkPad"
        ],
        "Accessories": [
            "Keyboard",
            "Mouse",
            "Headphones",
            "Monitor"
        ]
    },

    "Furniture": {
        "Living Room": [
            "Sofa",
            "Coffee Table",
            "TV Unit"
        ],
        "Office": [
            "Office Chair",
            "Office Desk",
            "Bookshelf"
        ]
    },

    "Fashion": {
        "Men": [
            "T-Shirt",
            "Jeans",
            "Shoes"
        ],
        "Women": [
            "Dress",
            "Handbag",
            "Sneakers"
        ]
    },

    "Grocery": {
        "Food": [
            "Rice",
            "Oil",
            "Milk",
            "Sugar"
        ],
        "Snacks": [
            "Chips",
            "Biscuits",
            "Chocolate"
        ]
    }
}

payments = [
    "UPI",
    "Cash",
    "Credit Card",
    "Debit Card",
    "Net Banking"
]

shipping = [
    "Standard",
    "Express",
    "Same Day"
]

segments = [
    "Consumer",
    "Corporate",
    "Home Office"
]

rows = []

for i in range(10000):

    region = random.choice(list(regions.keys()))
    city = random.choice(regions[region])

    category = random.choice(list(categories.keys()))
    subcategory = random.choice(list(categories[category].keys()))
    product = random.choice(categories[category][subcategory])

    quantity = random.randint(1, 8)

    price = random.randint(500, 80000)

    discount = random.choice([0,5,10,15,20,25])

    sales = quantity * price

    discount_amount = sales * discount / 100

    final_sales = sales - discount_amount

    profit = final_sales * random.uniform(0.08,0.35)

    rows.append({

        "Order ID":100000+i,

        "Order Date":fake.date_between(
            start_date="-2y",
            end_date="today"
        ),

        "Customer":fake.name(),

        "Age":random.randint(18,65),

        "Gender":random.choice([
            "Male",
            "Female"
        ]),

        "Region":region,

        "City":city,

        "Category":category,

        "Sub Category":subcategory,

        "Product":product,

        "Quantity":quantity,

        "Unit Price":price,

        "Discount %":discount,

        "Sales":round(final_sales,2),

        "Profit":round(profit,2),

        "Payment":random.choice(payments),

        "Shipping":random.choice(shipping),

        "Segment":random.choice(segments),

        "Rating":round(random.uniform(3.5,5),1)

    })

df = pd.DataFrame(rows)

df.to_csv("sales_data.csv", index=False)

print("Dataset Created Successfully")
print(df.head())
print(df.shape)