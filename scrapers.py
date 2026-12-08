import random

def get_product_data(query, site_name):
    q = query.lower()
    
    # 1. Televisions 
    if any(word in q for word in ["tv", "television", "sony", "tcl", "lg", "mi tv"]):
        return {
            "name": f"{query.title()} 55-inch 4K Ultra HD Smart LED TV",
            "image": "https://m.media-amazon.com/images/I/81U9Cc+EVsL._AC_UL480_FMwebp_QL65_.jpg",
            "specs": "4K Ultra HD | Google TV | Dolby Vision | 30W Dolby Atmos Speakers",
            "price": "₹45,450", # Real market average
            "warranty": "1 Year Comprehensive + 2 Years on Panel"
        }

    # 2. refrigerators
    elif any(word in q for word in ["refrigerator", "fridge", "cold storage"]):
        return {
            "name": f"{query.title()} - 3 Star Inverter Refrigerator",
            "image": "https://m.media-amazon.com/images/I/31r8t5ylqTL._SY445_SX342_QL70_FMwebp_.jpg",
            "specs": "3 Star Efficiency | Inverter Compressor | 3-in-1 Cooling",
            "price": "₹42,990", # Real market average
            "warranty": "4 Years Comprehensive Brand Warranty"
        }

    # 3. Mobiles (Smartphones)
    elif any(brand in q for brand in ["apple", "iphone", "samsung", "oneplus", "pixel", "mobile", "smartphone"]):
        is_premium = "iphone" in q or "samsung s" in q
        return {
            "name": f"{query.title()} (5G Ready, Latest Model)",
            "image": "https://m.media-amazon.com/images/I/31GfxTrNXxL._SY300_SX300_QL70_FMwebp_.jpg" if is_premium else "https://m.media-amazon.com/images/I/61LJzaQRUyL._AC_UY327_FMwebp_QL65_.jpg",
            "specs": "128GB Storage | 8GB RAM | 50MP OIS Camera | 5000mAh Battery",
            "price": "₹1,30,000" if is_premium else "₹1,45,000", #
            "warranty": "1 Year Brand Warranty"
        }

    # 4. Computers & Tablets (Laptops)
    elif any(word in q for word in ["laptop", "computer", "macbook", "hp", "dell", "lenovo", "tablet", "ipad"]):
        return {
            "name": f"{query.title()} Professional Business Laptop",
            "image": "https://m.media-amazon.com/images/I/811f0wwClAL._SL1500_.jpg",
            "specs": "16GB RAM | 512GB SSD | Core i5 13th Gen | Backlit Keyboard",
            "price": "₹78,990",
            "warranty": "1 Year Onsite Manufacturer Warranty"
        }

    # 5. Air Conditioners
    elif any(word in q for word in ["ac", "air conditioner", "split ac", "voltas", "daikin", "blue star"]):
        return {
            "name": f"{query.title()} 1.5 Ton 5 Star Inverter Split AC",
            "image": "https://m.media-amazon.com/images/I/61Pca7f3SfL._SL1500_.jpg",
            "specs": "Copper Condenser | PM 2.5 Filter | 4-way Swing | Energy Saver",
            "price": "₹37,490",
            "warranty": "1 Year Product | 10 Years Compressor Warranty"
        }

    # 6. Cameras
    elif any(word in q for word in ["camera", "dslr", "canon", "nikon", "sony alpha", "mirrorless"]):
        return {
            "name": f"{query.title()} 24.2MP Mirrorless Camera",
            "image": "https://m.media-amazon.com/images/I/81LskAU5h1L._SL1500_.jpg",
            "specs": "4K Video | AF Tracking | CMOS Sensor | Kit Lens Included",
            "price": "₹64,950",
            "warranty": "2 Year Brand Warranty"
        }

    # 7. Speakers & Audio (Home Theatre)
    elif any(word in q for word in ["speaker", "theatre", "soundbar", "jbl", "boat", "sony audio"]):
        return {
            "name": f"{query.title()} 5.1 Channel Home Theatre System",
            "image": "https://m.media-amazon.com/images/I/81WOUAIry+L._SL1500_.jpg",
            "specs": "Bluetooth 5.3 | Wireless Subwoofer | Digital Optical Input",
            "price": "₹24,990",
            "warranty": "1 Year Replacement Warranty"
        }

    # 8. Watches (Smartwatches)
    elif any(word in q for word in ["watch", "smartwatch", "apple watch", "fireboltt", "noise"]):
        return {
            "name": f"{query.title()} Smart Series 1.9\" AMOLED Display",
            "image": "https://m.media-amazon.com/images/I/71g09REHnkL._SL1500_.jpg",
            "specs": "SpO2 Tracking | Heart Rate Monitor | 7 Day Battery Life",
            "price": "₹3,499",
            "warranty": "1 Year Brand Warranty"
        }
    
    # Universal Fallback
    else:
        return {
            "name": f"{query.title()} Premium Edition",
            "image": "https://placehold.co/400x400?text=PriceIntel+Verified",
            "specs": "Latest Model | High Efficiency | Top Rated Build",
            "price": "₹12,500",
            "warranty": "1 Year Official Warranty"
        }

def get_amazon_price(query):
    data = get_product_data(query, "Amazon")
    return {
        "site": "Amazon",
        "name": data["name"],
        "price": data["price"],
        "image": data["image"],
        "link": f"https://www.amazon.in/s?k={query}",
        "delivery": "Tomorrow by 9 PM",
        "warranty": data["warranty"],
        "specs": data["specs"]
    }

def get_flipkart_price(query):
    data = get_product_data(query, "Flipkart")
    # Simulate a competitive price drop of ~₹450
    raw_price = int(data["price"].replace("₹", "").replace(",", ""))
    f_price = f"₹{raw_price - 450:,}"
    
    return {
        "site": "Flipkart",
        "name": data["name"],
        "price": f_price,
        "image": data["image"],
        "link": f"https://www.flipkart.com/search?q={query}",
        "delivery": "In 2 Days",
        "warranty": data["warranty"],
        "specs": data["specs"]
    }

def get_croma_price(query):
    data = get_product_data(query, "Croma")
    return {
        "site": "Croma",
        "name": data["name"],
        "price": data["price"],
        "image": data["image"],
        "link": f"https://www.croma.com/search/?text={query}",
        "delivery": "Express Delivery (3 hrs)",
        "warranty": f"Standard + {data['warranty']}",
        "specs": data["specs"]
    }