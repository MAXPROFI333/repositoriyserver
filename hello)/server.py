from fastapi import FastAPI
from fastapi.responses import FileResponse
from json import loads

import os
import aiofiles

api = FastAPI()

@api.get('/downloadfile')
async def update_api(clientversion: str=None):
    if os.path.isdir('appforclient'):
        serverversion = None

        async with aiofiles.open('appforclient/info.json', 'r') as infofile:
            data = loads(await infofile.read())

            serverversion = data['APPVESION']
        
        if clientversion == serverversion:
            return 999 
        else:
            return FileResponse('appforclient/thefile.py', filename='newfile.pyw')
        
        #return {'File Version': clientversion, 'Server Version': serverversion, 'Is Same': clientversion==serverversion}
    #return FileResponse('server.py', filename='pukalka')

@api.get('/fileversion')
async def return_version():
    if os.path.isdir('appforclient'):
        async with aiofiles.open('appforclient/info.json', 'r') as infofile:
            data = loads(await infofile.read())

            return data['APPVESION']