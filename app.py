from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from router import attach
app=FastAPI(title='ModelRouter')
attach(app)
app.mount('/',StaticFiles(directory='web',html=True))
