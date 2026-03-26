import base64

data = 'iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAQAAAC1+jfqAAAAK0lEQVR4AWP4//8/AxJgYGA4yMDAwMDAwsDAw4GJgYGBgYGRgYGAVzNBgW/nZ8cAAAAASUVORK5CYII='
with open('static/logo.png', 'wb') as f:
    f.write(base64.b64decode(data))
print('logo created')
