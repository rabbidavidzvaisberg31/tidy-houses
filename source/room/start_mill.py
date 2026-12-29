"""Furnishes the windmill home -> site/start_mill.json"""
from startlib import *
H=House('mill')
H.S.update({'ext.0':['brick','#d9b9a6'],'ext.1':['thatch','#d9cdb8'],'ext.4':['paint','#f3efe4']})
H.save()
