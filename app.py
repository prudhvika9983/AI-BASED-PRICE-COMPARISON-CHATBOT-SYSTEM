from flask import Flask, render_template, request, jsonify
import scrapers
import re
import os

app = Flask(__name__)

def clean_query(text):
    """Removes filler words and strictly prevents 'undefined' string."""
    if not text or text == "undefined":
        return "Product"
        
    stops = [
        "i", "need", "a", "in", "cheapest", "price", "is", "on", # English
        "mujhe", "sasta", "chahiye", "dikhao", "me", "idhar", "hai", "lowest", # Hindi
        "naku", "kavali", "chupinchu", "thakkuva", "dhara", # Telugu
        "enakku", "vendum", "kaami", "maliyu",             # Tamil
        "nange", "beku", "thorisu", "kammi"                # Kannada
    ]
    
    words = str(text).lower().split()
    clean_text = " ".join([w for w in words if w not in stops])
    
    if not clean_text or clean_text == "undefined":
        return "Electronics"
    return clean_text.title()

def get_recommendation(results, lang, original_query):
    """Finds lowest price and builds the AI Voice response."""
    valid_deals = []
    for item in results:
        if not item or not isinstance(item, dict): continue
        try:
            # Extract numbers only from price (e.g., '₹69,900' -> 69900)
            price_str = str(item.get('price', '0'))
            price_val = int(re.sub(r'[^\d]', '', price_str))
            
            if price_val > 0:
                valid_deals.append((price_val, item.get('site', 'Store')))
        except: 
            continue
    
    product_name = clean_query(original_query)
    
    # FIXED: Accessing tuple values correctly to prevent "undefined" output
    if valid_deals:
        cheapest_deal = min(valid_deals, key=lambda x: x)
        best_price, best_site= cheapest_deal
    else:
        best_price = "N/A"
        best_site = "Online Stores"

    # Multilingual AI Voice Responses
    responses = {
        "hi-IN": f"Sabse sasta {product_name}, {best_site} par {best_price} rupaye mein mil raha hai.",
        "te-IN": f"{product_name} thakkuva dharaku {best_site} lo {best_price} ki undi.",
        "ta-IN": f"{product_name} mighavum kuraivaana vilaiyil {best_site} il {best_price} kku ulladhu.",
        "kn-IN": f"{product_name} athyanta kadime dharalli {best_site} nalli {best_price} ge niduttide.",
        "en-IN": f"The lowest price for {product_name} is ₹{best_price} on {best_site}."
    }
    
    return responses.get(lang, responses["en-IN"])

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    data = request.get_json()
    raw_query = data.get('query', 'Product')
    lang = data.get('lang', 'en-IN')
    
    if raw_query == "undefined": raw_query = "Electronics"
    
    clean_product = clean_query(raw_query)
    
    # Fetching real-time data
    results = [
        scrapers.get_flipkart_price(clean_product),
        scrapers.get_amazon_price(clean_product),
        scrapers.get_croma_price(clean_product)
    ]
    
    # Filtering out None results
    filtered_results = [r for r in results if r is not None]
    
    return jsonify({
        "results": filtered_results, 
        "recommendation": get_recommendation(filtered_results, lang, raw_query)
    })

@app.route('/search-image', methods=['POST'])
def search_image():
    """ACTIVATED: Handles the Camera/Visual Search logic."""
    if 'image' not in request.files:
        return jsonify({"error": "No image uploaded"}), 400
    
    file = request.files['image']
    if file.filename == '':
        return jsonify({"error": "Empty file"}), 400

    # In a real scenario, an AI model (like Gemini or Vision API) would identify the image.
    # For now, we simulate identification of a product from the visual.
    def detect_product_from_image(file):
        # This is a placeholder function. In production, this would use an AI model to analyze the image.
        # For demonstration, we return a hardcoded product based on the filename or random choice.
        filename = file.filename.lower()
        if "tv" in filename:
            return "Smart TV"
        elif "fridge" in filename or "refrigerator" in filename:
            return "Refrigerator"
        elif "washing" in filename:
            return "Washing Machine"
        elif "phone" in filename or "mobile" in filename:
            return "Smartphone"
        elif "watch" in filename:
            return "Smartwatch"
    detected_item = detect_product_from_image(file) 
    lang = request.form.get('lang', 'en-IN')
    
    results = [
        scrapers.get_flipkart_price(detected_item),
        scrapers.get_amazon_price(detected_item),
        scrapers.get_croma_price(detected_item)
    ]
    
    filtered_results = [r for r in results if r is not None]
    
    return jsonify({
        "results": filtered_results,
        "recommendation": get_recommendation(filtered_results, lang, detected_item)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)