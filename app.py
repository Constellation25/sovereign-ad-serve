from fastapi import FastAPI
app=FastAPI(title='sovereign-ad-serve')
@app.get('/api/health')
def h(): return {'status':'ok','node':'sovereign-ad-serve'}
