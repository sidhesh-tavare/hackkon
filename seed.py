import os
import sys

# Force the directory containing seed.py into the absolute front of Python's search path
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# Now your imports will execute seamlessly
import uuid
from app.database import SessionLocal, engine, Base
from app.models import Customer, Warehouse, Product

def seed_database():
    print("🔄 Resetting database tables...")
    # This deletes all old data and recreates fresh tables (Perfect for Hackathon resets)
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    print("🇮🇳 Injecting Indian context mock data...")

    # ---------------------------------------------------------
    # 1. CREATE INDIAN CUSTOMERS
    # ---------------------------------------------------------
    customer = Customer(
        name="Aarav Sharma",
        email="aarav.sharma@example.in",
        phone="+91-9876543210",
        address_line1="Flat 402, Godrej Woods",
        pincode="400076",
        city="Mumbai",
        state="Maharashtra",
        green_credits=150.0
    )
    db.add(customer)

    # ---------------------------------------------------------
    # 2. CREATE INDIAN WAREHOUSE NETWORK
    # ---------------------------------------------------------
    w_primary = Warehouse(
        name="Bhiwandi Fulfillment Center (BOM5)", type="PRIMARY",
        address_line1="Logistics Park, Mumbai-Nashik Highway",
        pincode="421302", city="Bhiwandi", state="Maharashtra", 
        capacity=50000, current_occupancy=14500
    )
    w_secondary = Warehouse(
        name="Gurugram Liquidation Hub (DEL3)", type="SECONDARY",
        address_line1="Sector 8, IMT Manesar",
        pincode="122051", city="Gurugram", state="Haryana", 
        capacity=20000, current_occupancy=15000
    )
    w_donation = Warehouse(
        name="Goonj NGO Partner Center", type="DONATION_CENTER",
        address_line1="Koramangala 8th Block",
        pincode="560095", city="Bengaluru", state="Karnataka", 
        capacity=5000, current_occupancy=1200
    )
    db.add_all([w_primary, w_secondary, w_donation])
    db.commit() # Commit to generate UUIDs for the products

    # ---------------------------------------------------------
    # 3. CREATE 20 PRODUCTS ACROSS 4 CATEGORIES
    # ---------------------------------------------------------
    products = [
        # CATEGORY 1: ELECTRONICS (5 Products)
        Product(
            name="OnePlus Nord CE 3 Lite 5G", category="Electronics", brand="OnePlus",
            original_price=19999.0, current_price=14500.0, condition="LIKE_NEW", grade="A", status="AVAILABLE",
            current_warehouse_id=w_primary.id,
            health_card={"batteryHealth": "100%", "physicalCondition": "Open Box, No Scratches", "images": ["https://via.placeholder.com/300x200?text=Grade+A+OnePlus"]}
        ),
        Product(
            name="boAt Airdopes 141 TWS Earbuds", category="Electronics", brand="boAt",
            original_price=1499.0, current_price=800.0, condition="REFURBISHED", grade="B", status="AVAILABLE",
            current_warehouse_id=w_primary.id,
            health_card={"batteryHealth": "90%", "physicalCondition": "Minor scuffs on case", "images": ["https://via.placeholder.com/300x200?text=Grade+B+Airdopes"]}
        ),
        Product(
            name="HP 15s Intel Core i3 Laptop", category="Electronics", brand="HP",
            original_price=39990.0, current_price=22000.0, condition="FAIR", grade="C", status="AVAILABLE",
            current_warehouse_id=w_secondary.id,
            health_card={"batteryHealth": "75%", "physicalCondition": "Dents on corner, missing charger", "images": ["https://via.placeholder.com/300x200?text=Grade+C+HP+Laptop"]}
        ),
        Product(
            name="Noise ColorFit Pro 4 Smartwatch", category="Electronics", brand="Noise",
            original_price=2999.0, current_price=1200.0, condition="REFURBISHED", grade="B", status="AVAILABLE",
            current_warehouse_id=w_primary.id,
            health_card={"batteryHealth": "95%", "physicalCondition": "Replaced strap", "images": ["https://via.placeholder.com/300x200?text=Grade+B+Smartwatch"]}
        ),
        Product(
            name="Mi 10000mAh Power Bank", category="Electronics", brand="Xiaomi",
            original_price=1199.0, current_price=0.0, condition="POOR", grade="D", status="RECYCLED",
            current_warehouse_id=w_secondary.id,
            health_card={"batteryHealth": "Dead", "physicalCondition": "Swollen battery", "images": ["https://via.placeholder.com/300x200?text=Grade+D+PowerBank"]}
        ),

        # CATEGORY 2: APPAREL (5 Products)
        Product(
            name="Biba Women's Cotton Kurta Set", category="Apparel", brand="Biba",
            original_price=2599.0, current_price=1299.0, condition="LIKE_NEW", grade="A", status="AVAILABLE",
            current_warehouse_id=w_primary.id,
            health_card={"fabricIntegrity": "Perfect", "issues": "Tags removed, unused", "images": ["https://via.placeholder.com/300x200?text=Grade+A+Kurta"]}
        ),
        Product(
            name="Levi's Men 512 Slim Tapered Jeans", category="Apparel", brand="Levi's",
            original_price=3299.0, current_price=1500.0, condition="REFURBISHED", grade="B", status="AVAILABLE",
            current_warehouse_id=w_primary.id,
            health_card={"fabricIntegrity": "Good", "issues": "Slight fade on knees", "images": ["https://via.placeholder.com/300x200?text=Grade+B+Jeans"]}
        ),
        Product(
            name="Puma Graphic Printed T-Shirt", category="Apparel", brand="Puma",
            original_price=999.0, current_price=300.0, condition="FAIR", grade="C", status="AVAILABLE",
            current_warehouse_id=w_secondary.id,
            health_card={"fabricIntegrity": "Average", "issues": "Print slightly cracked", "images": ["https://via.placeholder.com/300x200?text=Grade+C+Puma+Tee"]}
        ),
        Product(
            name="Manyavar Men's Silk Blend Kurta", category="Apparel", brand="Manyavar",
            original_price=4999.0, current_price=2500.0, condition="LIKE_NEW", grade="A", status="AVAILABLE",
            current_warehouse_id=w_primary.id,
            health_card={"fabricIntegrity": "Perfect", "issues": "Wrong size ordered", "images": ["https://via.placeholder.com/300x200?text=Grade+A+Manyavar"]}
        ),
        Product(
            name="Sparx Men's Running Shoes", category="Apparel", sub_category="Footwear", brand="Sparx",
            original_price=1299.0, current_price=0.0, condition="POOR", grade="D", status="DONATED",
            current_warehouse_id=w_donation.id,
            health_card={"fabricIntegrity": "Torn", "issues": "Sole separated", "images": ["https://via.placeholder.com/300x200?text=Grade+D+Shoes"]}
        ),

        # CATEGORY 3: FURNITURE (5 Products)
        Product(
            name="Wakefit Orthopedic Memory Foam Mattress", category="Furniture", brand="Wakefit",
            original_price=12500.0, current_price=6000.0, condition="REFURBISHED", grade="B", status="AVAILABLE",
            current_warehouse_id=w_secondary.id,
            health_card={"structuralIntegrity": "Perfect", "issues": "Stained outer cover, sanitized", "images": ["https://via.placeholder.com/300x200?text=Grade+B+Mattress"]}
        ),
        Product(
            name="Green Soul Ergonomic Office Chair", category="Furniture", brand="Green Soul",
            original_price=8990.0, current_price=4500.0, condition="LIKE_NEW", grade="A", status="AVAILABLE",
            current_warehouse_id=w_primary.id,
            health_card={"structuralIntegrity": "Perfect", "issues": "None, assembled but unused", "images": ["https://via.placeholder.com/300x200?text=Grade+A+Chair"]}
        ),
        Product(
            name="Nilkamal Plastic Dining Chair Set", category="Furniture", brand="Nilkamal",
            original_price=2400.0, current_price=1000.0, condition="FAIR", grade="C", status="AVAILABLE",
            current_warehouse_id=w_secondary.id,
            health_card={"structuralIntegrity": "Stable", "issues": "Deep scratches on seat", "images": ["https://via.placeholder.com/300x200?text=Grade+C+Plastic+Chair"]}
        ),
        Product(
            name="Pepperfry Engineered Wood Bookshelf", category="Furniture", brand="Pepperfry",
            original_price=4500.0, current_price=2200.0, condition="REFURBISHED", grade="B", status="AVAILABLE",
            current_warehouse_id=w_primary.id,
            health_card={"structuralIntegrity": "Good", "issues": "Minor chip on bottom shelf", "images": ["https://via.placeholder.com/300x200?text=Grade+B+Bookshelf"]}
        ),
        Product(
            name="Solimo Bean Bag Cover (XL)", category="Furniture", brand="Amazon Brand - Solimo",
            original_price=999.0, current_price=0.0, condition="POOR", grade="D", status="RECYCLED",
            current_warehouse_id=w_secondary.id,
            health_card={"structuralIntegrity": "Compromised", "issues": "Torn seams", "images": ["https://via.placeholder.com/300x200?text=Grade+D+Bean+Bag"]}
        ),

        # CATEGORY 4: HOME APPLIANCES (5 Products)
        Product(
            name="Prestige Iris 750 Watt Mixer Grinder", category="Home Appliances", brand="Prestige",
            original_price=3499.0, current_price=1800.0, condition="REFURBISHED", grade="B", status="AVAILABLE",
            current_warehouse_id=w_primary.id,
            health_card={"functionalStatus": "Fully Working", "issues": "Missing small chutney jar", "images": ["https://via.placeholder.com/300x200?text=Grade+B+Mixer"]}
        ),
        Product(
            name="Philips Dry Iron", category="Home Appliances", brand="Philips",
            original_price=799.0, current_price=450.0, condition="LIKE_NEW", grade="A", status="AVAILABLE",
            current_warehouse_id=w_primary.id,
            health_card={"functionalStatus": "Fully Working", "issues": "Box damaged in transit", "images": ["https://via.placeholder.com/300x200?text=Grade+A+Iron"]}
        ),
        Product(
            name="Eureka Forbes Quick Clean Vacuum", category="Home Appliances", brand="Eureka Forbes",
            original_price=4500.0, current_price=1500.0, condition="FAIR", grade="C", status="AVAILABLE",
            current_warehouse_id=w_secondary.id,
            health_card={"functionalStatus": "Low Suction", "issues": "Needs new filter, scratched body", "images": ["https://via.placeholder.com/300x200?text=Grade+C+Vacuum"]}
        ),
        Product(
            name="LG 20L Microwave Oven", category="Home Appliances", brand="LG",
            original_price=6500.0, current_price=3800.0, condition="REFURBISHED", grade="B", status="AVAILABLE",
            current_warehouse_id=w_primary.id,
            health_card={"functionalStatus": "Fully Working", "issues": "Glass turntable replaced", "images": ["https://via.placeholder.com/300x200?text=Grade+B+Microwave"]}
        ),
        Product(
            name="Kent RO Water Purifier", category="Home Appliances", brand="Kent",
            original_price=15000.0, current_price=0.0, condition="POOR", grade="D", status="DONATED",
            current_warehouse_id=w_donation.id,
            health_card={"functionalStatus": "Broken Pump", "issues": "Requires major part replacement", "images": ["https://via.placeholder.com/300x200?text=Grade+D+Purifier"]}
        )
    ]
    db.add_all(products)
    db.commit()

    print("✅ Success! Database rebuilt with 20 Indian products across 4 categories.")
    db.close()

if __name__ == "__main__":
    seed_database()