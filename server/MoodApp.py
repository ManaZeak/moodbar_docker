from flask import Flask, request, json
import subprocess

app = Flask(__name__)

@app.post('/generate_mood')
def generateMoodbar():
    # Loads the JSON into an object.
    data = json.loads(request.data)

    # Checking the parameters.
    if 'source' not in data:
        return 'Missing source argument', 400
    if 'destination' not in data:
        return 'Missing destination argument', 400
    if 'resolution' not in data:
        return 'Missing resolution argument', 400
    resolution = str(data['resolution'])
    print('Generating moodbar for : ' + data['source'] + ' with resolution : ' + resolution, flush=True)

    # Launching the command with the parameter.
    process = subprocess.run(['moodbar', '-o', data['destination'], data['source'], resolution])

    if process.returncode != 0:
        return 'error', 503

    return 'ok', 200
