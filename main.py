from fastapi import FastAPI

app = FastAPI() #objeto do fastAPI

@app.get('/api/hello') #decorator
def hello():
	return {"message": "Hello, world!"}