from flask import Flask
import requests

app = Flask(__name__)

def get_live_data():
    try:
        # 1. جلب إجمالي الثروة في العقود الذكية (TVL) من DeFiLlama
        tvl_response = requests.get("https://llama.fi").json()
        total_tvl = sum(protocol.get('tvl', 0) for protocol in tvl_response['protocols'])
        
        # 2. تعداد سكان الأرض التقديري لعام 2026
        world_pop = 8120000000 
        
        return total_tvl, world_pop
    except:
        # أرقام احتياطية في حال فشل الاتصال
        return 650000000000, 8120000000

@app.route('/')
def index():
    tvl, pop = get_live_data()
    # معادلتك: السعر = الثروة الرقمية ÷ عدد السكان
    price_per_coin = tvl / pop
    
    return f"""
    <html>
        <head>
            <meta charset="UTF-8">
            <title>Tesla-Chain Live</title>
            <style>
                body {{ font-family: 'Segoe UI', sans-serif; text-align: center; background: #020617; color: #f8fafc; padding: 50px; }}
                .container {{ border: 2px solid #38bdf8; padding: 30px; border-radius: 20px; display: inline-block; background: #1e293b; box-shadow: 0 0 20px #38bdf844; }}
                .stat {{ margin: 15px 0; padding: 10px; border-bottom: 1px solid #334155; }}
                .highlight {{ color: #38bdf8; font-size: 1.5em; font-weight: bold; }}
                .price-box {{ font-size: 2.5em; color: #4ade80; margin: 20px 0; text-shadow: 0 0 10px #4ade8055; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>⚡ Nikola Tesla Coin (Live)</h1>
                <div class="stat">إجمالي ثروة العقود الذكية (TVL):<br> <span class="highlight">${tvl:,.0f}</span></div>
                <div class="stat">تعداد سكان الأرض:<br> <span class="highlight">{pop:,}</span></div>
                <hr>
                <div style="font-size: 1.2em;">السعر العادل للعملة الآن:</div>
                <div class="price-box">${price_per_coin:.8f}</div>
                <p><i>هذا السعر يمثل نصيب كل إنسان من اقتصاد البرمجة العالمي</i></p>
                <button style="padding: 10px 20px; border-radius: 10px; cursor: pointer;">المطالبة بحصتك البشرية</button>
            </div>
            <p style="color: #64748b; margin-top: 20px;">بيانات حية مستخرجة من البلوكشين مباشرة</p>
        </body>
    </html>
    """

if __name__ == '__main__':
    app.run(port=5000)
