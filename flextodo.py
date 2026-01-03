from urlrequest import UrlRequest as requests
import json
from datetime import datetime, timedelta
import time
import os

geturl = os.getenv('GETURL')
xclient = os.getenv('XCLIENT')
xapiuser = os.getenv('XAPIUSER')
xapikey = os.getenv('XAPIKEY')

def editdate(taskdict:dict):
    days = int(taskdict.get('text').strip('[').split('W')[0])
    datestring = taskdict.get('date')
    dateobj = datetime.strptime(datestring, '%Y-%m-%dT%H:%M:%S.%fZ')
    dateobj = dateobj + timedelta(days=days*7)
    taskdict['date'] = dateobj.strftime('%Y-%m-%dT%H:%M:%S.%fZ')
    return taskdict

def editcount(taskdict:dict):
    cutting = taskdict.get('text').split('W')[1].split(']')[0]
    newcurrent = 0
    current = int(cutting.split("/")[0])
    total = int(cutting.split("/")[1])

    if current <= 1:
        newcurrent = total
        taskdict = editdate(taskdict)
    else:
        newcurrent = current - 1

    taskdict['text'] = taskdict['text'].replace(f"{current}/{total}",f"{newcurrent}/{total}")

    posttask(taskdict)

def posttask(taskdict:dict):
    header = {
            "X-Client": xclient,
            "x-api-user": xapiuser,
            "x-api-key": xapikey}
    print(header)
    
    senddict = {}
    senddict['text'] = taskdict.get('text')
    senddict['type'] = "todo"
    senddict['notes'] = taskdict.get('notes')
    senddict['date'] = taskdict.get('date')
    senddict['priority'] = taskdict.get('priority')
    print(taskdict)
    res = requests.post(
        'https://habitica.com/api/v3/tasks/user',
        json=senddict,
        headers=header)
    print(json.dumps(res.json(),indent=4))

def pullhook(bin):
    res = requests.get(bin)
    res = json.loads(res.text)['content']['task']
    if "[" in res['text'][0]:
        editcount(res)

if __name__ == '__main__':
    while True:
        try:
            pullhook(geturl)
        except Exception as e:
            print(e)
        time.sleep(60)
