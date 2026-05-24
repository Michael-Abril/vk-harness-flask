import os
from flask import Flask
app=Flask(__name__)
@app.route('/')
def root(): return 'flask ok env='+os.environ.get('VARITY_TEST_ENV','unset')
@app.route('/env')
def env(): return 'ENV='+os.environ.get('VARITY_TEST_ENV','unset')
