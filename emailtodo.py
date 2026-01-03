from  urlrequest import UrlRequest
import genericemailparse
import json
import os
import time

emmailuser = os.getenv('EMAIL_USER')
emmailpass = os.getenv('EMAIL_PASS')
emmaildomain = os.getenv('EMAIL_DOMAIN')

xclient = os.getenv('XCLIENT')
xapiuser = os.getenv('XAPIUSER')
xapikey = os.getenv('XAPIKEY')

header = {
    "X-Client": xclient,
    "x-api-user": xapiuser,
    "x-api-key": xapikey}

def send_out(url:str,params:dict,method:str='POST'):
    res = UrlRequest(url=url,json=params,method=method,headers=header)
    print(json.dumps(res.json(),indent=4))

def createtodo(text:str | list,note:str=""):
    
    parms = {"text":text, "type":"todo"}
    
    if isinstance(note, list):
        parms['checklist'] = note
    else:
        parms['notes'] = note
        
    send_out('https://habitica.com/api/v3/tasks/user',parms,'POST')

def getemail():

    def listornote(bodyplain:str):
        bodyplainlist = bodyplain.strip().split('\r\n')
        print(bodyplainlist)
        if len(bodyplainlist) >= 2:
            buildlist = []
            for line in bodyplainlist:
                buildlist.append({"text":line.strip(),"completed":False})
            return buildlist
        return bodyplain.strip()

    res = genericemailparse.getemail(emmailuser,emmailpass,emmaildomain,delete=True)
    
    createtodo(res['subject'], listornote(res['bodyplain'])) # type: ignore

if __name__ == '__main__':
    while True:
        try:
            getemail()
        except Exception as e:
            print(e)
        time.sleep(60)