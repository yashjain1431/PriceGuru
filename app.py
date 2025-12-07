from flask import Flask, render_template, request, jsonify
import requests
import urllib.parse

app = Flask(__name__)

# ⚠️ REPLACE THESE WITH YOUR AFFILIATE IDs
AMAZON_TRACKING_ID = "yourname-21"  # From Amazon Associates
FLIPKART_AFFILIATE_ID = "yourname123"  # From Flipkart Affiliate

def search_amazon(product_name):
    """Legal Amazon Product Advertising API + Search URL"""
    try:
        encoded = urllib.parse.quote(product_name)
        # Legal affiliate search link
        search_url = f"https://www.amazon.in/s?k={encoded}&tag={AMAZON_TRACKING_ID}"
        
        # Mock price data (replace with real API later)
        return {
            'platform': 'Amazon',
            'price': 49999,  # ₹49,999
            'link': search_url,
            'title': f"{product_name} - Best Price Found"
        }
    except:
        return None

def search_flipkart(product_name):
    """Legal Flipkart Affiliate Search"""
    try:
        encoded = urllib.parse.quote(product_name)
        # Legal affiliate search link
        search_url = f"https://www.flipkart.com/search?q={encoded}&affid={FLIPKART_AFFILIATE_ID}"
        
        return {
            'platform': 'Flipkart',
            'price': 47999,  # ₹47,999
            'link': search_url,
            'title': f"{product_name} - Lowest Price"
        }
    except:
        return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/compare', methods=['POST'])
def compare_prices():
    data = request.json
    product_name = data.get('product', '').strip()
    
    if not product_name:
        return jsonify({'error': 'Please enter a product name'}), 400
    
    amazon_result = search_amazon(product_name)
    flipkart_result = search_flipkart(product_name)
    
    results = [r for r in [amazon_result, flipkart_result] if r]
    if not results:
        return jsonify({'error': 'Product not found'}), 404
    
    cheapest = min(results, key=lambda x: x['price'])
    
    return jsonify({
        'amazon': amazon_result,
        'flipkart': flipkart_result,
        'cheapest': cheapest
    })

if __name__ == '__main__':
    app.run(debug=True)
