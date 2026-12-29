from flask import Flask
import redis

app = Flask(__name__)
cache = redis.Redis(host='redis-db', port=6379)

@app.route('/')
def hello():
    count = cache.incr('hits')
    return f"""
    <div style="font-family: Arial; text-align: center; margin-top: 80px;">
        <h1>Samia's Multi-Container App!</h1>
        <h2>Total Page Visits (Saved in Redis DB): <span style="color: #0284c7;">{count}</span></h2>
        <p>App Container + Database Container talking to each other!</p>
    </div>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
